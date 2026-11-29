package AJSpring.subminder.service;

import AJSpring.subminder.entity.Subscription;
import AJSpring.subminder.entity.User;
import AJSpring.subminder.repository.SubscriptionRepository;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.Comparator;
import java.util.List;
import java.util.Optional;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class SubscriptionService {

    private final SubscriptionRepository subscriptionRepository;

    public SubscriptionService(SubscriptionRepository subscriptionRepository) {
        this.subscriptionRepository = subscriptionRepository;
    }

    @Transactional
    public Subscription addSubscription(Subscription subscription) {
        ensureBillingDay(subscription);
        subscription.normalizeNextBillingDateTo(today());
        return subscriptionRepository.save(subscription);
    }

    @Transactional
    public Subscription updateSubscription(Subscription subscription) {
        ensureBillingDay(subscription);
        subscription.normalizeNextBillingDateTo(today());
        return subscriptionRepository.save(subscription);
    }

    @Transactional
    public void deleteSubscription(Subscription subscription) {
        subscriptionRepository.delete(subscription);
    }

    @Transactional
    public List<Subscription> getUserSubscriptions(User user) {
        return refreshBillingDates(subscriptionRepository.findByUserOrderByIdAsc(user));
    }

    @Transactional
    public List<Subscription> getUserSubscriptionsOrderedByNextBillingDate(User user) {
        // Normalizes before sorting so dates are ordered by their real next billing date.
        return getUserSubscriptions(user).stream()
                .sorted(Comparator.comparing(Subscription::getNextBillingDate))
                .toList();
    }

    @Transactional
    public List<Subscription> getAllSubscriptions() {
        return refreshBillingDates(subscriptionRepository.findAll());
    }

    public Optional<Subscription> findByIdAndUser(Long id, User user) {
        return subscriptionRepository.findByIdAndUser(id, user);
    }

    /** Keeps the anchor from drifting on rows created before the column existed. */
    private void ensureBillingDay(Subscription subscription) {
        if (subscription.getBillingDay() == null && subscription.getNextBillingDate() != null) {
            subscription.setBillingDay(subscription.getNextBillingDate().getDayOfMonth());
        }
    }

    private List<Subscription> refreshBillingDates(List<Subscription> subscriptions) {
        LocalDateTime today = today();
        subscriptions.forEach(subscription -> subscription.normalizeNextBillingDateTo(today));
        return subscriptions;
    }

    private static LocalDateTime today() {
        return LocalDate.now().atStartOfDay();
    }
}
