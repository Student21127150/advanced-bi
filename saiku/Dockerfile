FROM ghcr.io/spiculedata/saiku

# Add the PostgreSQL JDBC driver into the driver directory
RUN mkdir -p /drivers
ADD https://repo1.maven.org/maven2/org/postgresql/postgresql/42.7.3/postgresql-42.7.3.jar /drivers/postgresql.jar

# Copy seed artifacts into the image. The root repo Mondrian XML is copied from the build context.
COPY ../Vietnam_Trade_Analysis_Cube.mondrian.xml /opt/saiku-seed/data/Vietnam_Trade_Analysis_Cube.mondrian.xml
COPY tradedw.sds /opt/saiku-seed/datasources/tradedw.sds
COPY dashboards /opt/saiku-seed/homes-admin/
COPY seed-entrypoint.sh /opt/saiku-seed/seed-entrypoint.sh

RUN chmod +x /opt/saiku-seed/seed-entrypoint.sh

ENTRYPOINT ["/opt/saiku-seed/seed-entrypoint.sh"]
CMD ["serve"]
