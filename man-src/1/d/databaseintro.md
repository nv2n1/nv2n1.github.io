---
title: "databaseintro(1)"
name: "databaseintro"
section: "1"
letter: "d"
url: "/docs/linux/man/1-databaseintro/"
description: "databaseintro"
---

<h2>Database management in GRASS</h2> <h3>Attribute management in general</h3>
<p>GRASS can be linked to one or many database management systems (DBMS). The <i>db.*</i> set of commands provides basic SQL support for attribute management, while the <i>v.db.*</i> set of commands operates on the vector map (see Vector introduction).</p> <h3>Available drivers</h3>
<p>Available drivers are listed in SQL support in GRASS.</p>
<p><b>Notes</b>: <br/> The DBF driver provides only very limited SQL support (as DBF is not an SQL DB) while the other DBMS backends (such as SQLite, PostgreSQL, MySQL etc) provide full SQL support since the SQL commands are sent directly to the DBMS. For this reason, the SQLite driver is the default DBMI backend.</p> <h3>DB connection management</h3>
<p>The current database management settings are shown or modified with db.connect for current mapset. Available DBMI drivers are listed with db.drivers. Some DBMI backends require a user/password for driver/database to be set with db.login. In order to test a driver, run db.test.</p> <h3>Attribute data import and export</h3>
<p>Attribute data can be imported with db.in.ogr from various formats and exported with db.out.ogr. To internally copy a full table or selectively parts of it, use db.copy.</p>
<p>Further conversion tools:</p> <ul> <li>MDB Tools: Convert MS-Access data to SQL, DBF, etc.</li> <li>Using OpenOffice.org with SQL Databases</li>
</ul> <h3>SQL commands</h3>
<p>GRASS supports two main SQL operations, execution of an SQL statement (db.execute) and selection of data from a table (db.select). See the SQL help page for examples.</p> <h3>Managing the default DBMI settings</h3>
<p>Per default vector map attributes are stored in SQLite tables. This default definition can be modified with db.connect. If an external DBMS is used, db.login may be required.</p> <h3>Creating a database</h3>
<p>Specific commands are explained on the individual driver pages (these pages are only available if driver was compiled in this installation):</p> <ul> <li>DBF: see DBF page</li> <li>SQLite: SQLite page</li> <li>mySQL: mySQL and meSQL pages</li> <li>ODBC: ODBC page (connect to Oracle, etc.)</li> <li>PostgreSQL: PostgreSQL and PostGIS page</li>
</ul> <h3>Metadata</h3>
<p>All columns for a given table are listed with db.columns. The command db.describe describes a table in detail. To list all available tables for a given database, run db.tables.</p> <h3>Table maintenance</h3>
<p>To drop a column from a selected attribute table, use db.dropcolumn. With db.droptable an attribute table can be deleted.</p> <h3>Database Schema</h3>
<p>Currently schema support only works for PostgreSQL connections. Default schema can be set with db.connect. Note that the default schema will be used by all db.* modules.</p>
<p>db.tables returns ’schema.table’ if schemas are available in the database.</p> <h3>Migrating to a different database engine</h3>
<p>To migrate a GRASS database table (or a GRASS vector map) to a different DBMI engine, the best solution is to create a new MAPSET, define the DBMI settings accordingly with db.connect and if needed, db.login. Then the table of interest can be copied over with db.copy from the original MAPSET. Likewise, a vector map including its table(s) are copied from the original MAPSET to the current MAPSET with g.copy.</p> <h3>See also</h3> <ul> <li>Introduction into raster data processing</li> <li>Introduction into 3D raster data (voxel) processing</li> <li>Introduction into vector data processing</li> <li>Introduction into image processing</li> <li>Introduction into temporal data processing</li> <li>Projections and spatial transformations</li>
</ul> <h2>SOURCE CODE</h2>
<p>Available at: Database management in GRASS source code (history)</p>
<p>Accessed: Friday May 08 10:38:23 2026</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
