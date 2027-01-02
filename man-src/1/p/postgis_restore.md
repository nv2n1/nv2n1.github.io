---
title: "postgis_restore(1)"
name: "postgis_restore"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postgis_restore/"
description: "postgis_restore – restore a PostGIS database from an archive file created by pg_dump"
---

<p>postgis_restore – restore a PostGIS database from an archive file created by pg_dump</p>
 <h2>SYNTAX</h2>
<p>postgis_restore [<i>-v</i>] [<i>-L TOC</i>] [<i>-s schema</i>] <i>dumpfile</i></p>
 <h2>DESCRIPTION</h2>
<p>The postgis_restore command allows extracting SQL statements to re-create objects found in a custom dump of a PostGIS-enabled database while skipping the PostGIS specific objects.</p>
<p>This is only useful for dumps of databases in which PostGIS was enabled by loading the postgis.sql script. Dumps taken from databases in which PostGIS was enabled via <i>CREATE EXTENSION</i> will not have PostGIS objects in them so can safely be restored directly using <i>pg_restore</i>.</p>
<p>Note that this command only works with dumps using the custom format, which are those created with <i>pg_dump -Fc</i>.</p>
 <h2>USAGE</h2>
<p>Usage information is printed when the script is invoked with no arguments.</p>
 <h2>EXAMPLES</h2>
<p>Create a custom dump from <i>olddb</i>:</p>
<p>	pg_dump -Fc olddb &gt; olddb.dump</p>
<p>Create a new database <i>newdb</i>:</p>
<p>	createdb newdb</p>
<p>PostGIS-enable the new database:</p>
<p>	psql -c 'CREATE EXTENSION postgis' newdb</p>
<p>Restore your data:</p>
<p>	postgis_restore.pl olddb.dump | psql newdb</p>
 <h2>AUTHORS</h2>
<p>Originally written by Sandro Santilli &lt;strk@kbt.io&gt;.</p>
<p>More information is available at http://postgis.net</p>
