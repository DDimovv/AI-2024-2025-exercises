FROM eclipse-temurin:latest
WORKDIR /app/src
COPY 2.1.py /user/ddimi/OS
RUN []
ENV APP_VERSION='1.0'
EXPOSE 6060
CMD ["java", '-jar', 'to-copy.jar']
