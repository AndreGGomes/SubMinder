package AJSpring.subminder.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.time.YearMonth;

@Entity
@Table(name = "subscriptions")
public class Subscription {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private String name;

    @Column(nullable = false)
    private BigDecimal price;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false)
    private BillingCycle cycle;

    @Column(nullable = false)
    private LocalDateTime nextBillingDate;

    /**
     * Original day of the month the subscription is anchored to (1-31). Kept separately from {@link
     * #nextBillingDate} so a short month doesn't move the anchor: 31 means "last day of the month",
     * so a subscription anchored on the 31st bills on February 28/29 and returns to the 31st in
     * March.
     */
    @Column(name = "billing_day")
    private Integer billingDay;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "user_id", nullable = false)
    private User user;

    public Subscription() {}

    public Subscription(
            String name,
            BigDecimal price,
            BillingCycle cycle,
            LocalDateTime nextBillingDate,
            Integer billingDay,
            User user) {
        this.name = name;
        this.price = price;
        this.cycle = cycle;
        this.nextBillingDate = nextBillingDate;
        this.billingDay = billingDay;
        this.user = user;
    }

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public BigDecimal getPrice() {
        return price;
    }

    public void setPrice(BigDecimal price) {
        this.price = price;
    }

    public BillingCycle getCycle() {
        return cycle;
    }

    public void setCycle(BillingCycle cycle) {
        this.cycle = cycle;
    }

    public LocalDateTime getNextBillingDate() {
        return nextBillingDate;
    }

    public void setNextBillingDate(LocalDateTime nextBillingDate) {
        this.nextBillingDate = nextBillingDate;
    }

    public Integer getBillingDay() {
        return billingDay;
    }

    public void setBillingDay(Integer billingDay) {
        this.billingDay = billingDay;
    }

    public User getUser() {
        return user;
    }

    public void setUser(User user) {
        this.user = user;
    }

    /**
     * Moves the next billing date to the earliest cycle date anchored on {@link #billingDay} that
     * is not before {@code reference}. Dates in the past advance, and dates ahead of the reference
     * move back (for example when the machine clock is corrected), so the stored value only depends
     * on the anchor, the cycle and today. Every candidate date uses the anchor day clamped to the
     * month's length, so the anchor is never lost: Jan 31 -> Feb 28 -> Mar 31 -> Apr 30.
     */
    public void normalizeNextBillingDateTo(LocalDateTime reference) {
        if (nextBillingDate == null || reference == null) {
            return;
        }

        int anchorDay = anchorDay();
        long monthsPerCycle = cycle == BillingCycle.YEARLY ? 12 : 1;
        YearMonth target = YearMonth.from(nextBillingDate);
        LocalDateTime candidate = dateIn(target, anchorDay);

        YearMonth earlierMonth = target.minusMonths(monthsPerCycle);
        LocalDateTime earlier = dateIn(earlierMonth, anchorDay);
        while (!earlier.isBefore(reference)) {
            target = earlierMonth;
            candidate = earlier;
            earlierMonth = target.minusMonths(monthsPerCycle);
            earlier = dateIn(earlierMonth, anchorDay);
        }

        while (candidate.isBefore(reference)) {
            target = target.plusMonths(monthsPerCycle);
            candidate = dateIn(target, anchorDay);
        }

        this.nextBillingDate = candidate;
    }

    private LocalDateTime dateIn(YearMonth month, int anchorDay) {
        int day = Math.min(anchorDay, month.lengthOfMonth());
        return month.atDay(day).atTime(nextBillingDate.toLocalTime());
    }

    private int anchorDay() {
        if (billingDay == null) {
            return nextBillingDate.getDayOfMonth();
        }
        return Math.min(Math.max(billingDay, 1), 31);
    }
}
