FROM eclipse-temurin:25-jdk-alpine
WORKDIR /app

COPY .mvn/ .mvn/
COPY mvnw pom.xml ./
RUN chmod +x mvnw && sh ./mvnw dependency:go-offline

EXPOSE 8080
CMD ["sh", "./mvnw", "spring-boot:run"]