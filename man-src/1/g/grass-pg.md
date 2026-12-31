---
title: "grass-pg(1)"
name: "grass-pg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grass-pg/"
description: "grass-pg"
---

<h2>PostgreSQL DATABASE DRIVER</h2>
<p>PostgreSQL database driver enables GRASS to store vector attributes in PostgreSQL server.</p> <h2>Creating a PostgreSQL database</h2>
<p>A new database is created with createdb, see the PostgreSQL manual for details.</p> <h2>Connecting GRASS to PostgreSQL</h2>
<pre># example for connecting to a PostgreSQL server:
db.connect driver=pg database=mydb
db.login user=myname password=secret host=myserver.osgeo.org  # port=5432
db.connect -p
db.tables -p
</pre> <h3>Username and password</h3>
<p>From the PostgresQL manual:</p>
<p>The file <i>.pgpass</i> in a user’s home directory can contain passwords to be used if the connection requires a password (and no password has been specified otherwise). On Microsoft Windows the file is named <i>%APPDATA%\postgresql\pgpass.conf</i> (where <i>%APPDATA%</i> refers to the Application Data subdirectory in the user’s profile). Alternatively, a password file can be specified using the connection parameter passfile or the environment variable PGPASSFILE. This file should contain lines of the following format: <br/>
</p>
<pre>hostname:port:database:username:password
</pre> <h2>Supported SQL commands</h2>
<p>All SQL commands supported by PostgreSQL. It’s not possible to use C-like escapes (with backslash like \n etc) within the SQL syntax.</p> <h2>Operators available in conditions</h2>
<p>All SQL operators supported by PostgreSQL.</p> <h2>Adding an unique ID column</h2>
<p>Import vector module require an unique ID column which can be generated as follows in a PostgreSQL table: <br/>
</p>
<pre>db.execute sql=&quot;ALTER TABLE mytable ADD ID integer&quot;
db.execute sql=&quot;CREATE SEQUENCE mytable_seq&quot;
db.execute sql=&quot;UPDATE mytable SET ID = nextval(’mytable_seq’)&quot;
db.execute sql=&quot;DROP SEQUENCE mytable_seq&quot;
</pre> <h2>Attribute import into PostgreSQL</h2>
<p>CSV import into PostgreSQL: <br/>
</p>
<pre>\h copy
COPY t1 FROM ’filename’ USING DELIMITERS ’,’;
</pre> <h2>Geometry import from PostgreSQL table into GRASS</h2>
<p><i>v.in.db</i> creates a new vector (points) map from a database table containing coordinates. See here for examples.</p> <h2>PostGIS: PostgreSQL with vector geometry</h2>
<p>PostGIS: adds geographic object support to PostgreSQL.</p> <h3>Example: Import from PostGIS</h3>
<p>In an existing PostGIS database, create the following table: <br/>
</p>
<pre>CREATE TABLE test
(
 id serial NOT NULL,
 mytime timestamp DEFAULT now(),
 text varchar,
 wkb_geometry geometry,
 CONSTRAINT test_pkey PRIMARY KEY (id)
) WITHOUT OIDS;
# insert value
INSERT INTO test (text, wkb_geometry)
 VALUES (’Name’,geometryFromText(’POLYGON((600000 200000,650000
 200000,650000 250000,600000 250000,600000 200000))’,-1));
# register geometry column
select AddGeometryColumn (’postgis’, ’test’, ’geometry’, -1, ’GEOMETRY’, 2);
</pre>
<p>GRASS can import this PostGIS polygon map as follows: <br/>
</p>
<pre>v.in.ogr input=&quot;PG:host=localhost dbname=postgis user=neteler&quot; layer=test \
         output=test type=boundary,centroid
v.db.select test
v.info -t test
</pre> <h3>Geometry Converters</h3> <ul> <li>PostGIS with shp2pgsql: <br/> shp2pgsql -D lakespy2 lakespy2 test &gt; lakespy2.sql</li> <li>e00pg: E00 to PostGIS filter, see also <i>v.in.e00</i>.</li> <li>GDAL/OGR ogrinfo and ogr2ogr: GIS vector format converter and library, e.g. ArcInfo or SHAPE to PostGIS. <br/> ogr2ogr -f &quot;PostgreSQL&quot; shapefile ??</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>db.execute</i> <i></i></p>
<p>Database management in GRASS <br/> Help pages for database modules <br/> SQL support in GRASS <br/>
</p> <h2>REFERENCES</h2> <ul> <li>PostgreSQL web site</li> <li>pgAdmin graphical user interface</li> <li>GDAL/OGR PostgreSQL driver documentation</li>
</ul> <h2>SOURCE CODE</h2>
<p>Available at: PostgreSQL DATABASE DRIVER source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:54:02 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
