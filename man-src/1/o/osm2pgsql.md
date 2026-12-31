---

title: "osm2pgsql(1)"
name: "osm2pgsql"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osm2pgsql/"
description: "osm2pgsql – OpenStreetMap data to PostgreSQL converter"
---

<p>osm2pgsql – OpenStreetMap data to PostgreSQL converter</p> <h2>SYNOPSIS</h2>
<pre><code>osm2pgsql [OPTIONS] OSM-FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>osm2pgsql</b> imports OpenStreetMap data into a PostgreSQL/PostGIS database. It is an essential part of many rendering toolchains, the Nominatim geocoder and other applications processing OSM data.</p>
<p><b>osm2pgsql</b> can run in either “create” mode (the default) or in “append” mode (option <b>-a, --append</b>).</p>
<p>In “create” mode osm2pgsql will create the database tables required by the configuration and import the OSM file(s) specified on the command line into those tables. Note that you also have to use the <b>-s, --slim</b> option if you want your database to be updatable.</p>
<p>In “append” mode osm2pgsql will update the database tables with the data from OSM change files specified on the command line.</p>
<p>This man page can only cover some of the basics and describe the command line options. See the <a href="https://osm2pgsql.org/doc/manual.html">Osm2pgsql Manual</a> for more information.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (--). Mandatory arguments to long options are mandatory for short options too.</p> <h2>MAIN OPTIONS</h2>
<dl> 
<dt>-a, --append</dt> 
<dd>Run in append mode. Adds the OSM change file into the database without removing existing data.</dd> 
<dt>-c, --create</dt> 
<dd>Run in create mode. This is the default if <b>-a, --append</b> is not specified. Removes existing data from the database tables!</dd>
</dl> <h2>HELP/VERSION OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print help.</dd> 
<dt>-V, --version</dt> 
<dd>Print osm2pgsql version.</dd>
</dl> <h2>LOGGING OPTIONS</h2>
<dl> 
<dt>--log-level=LEVEL</dt> 
<dd>Set log level (`debug', `info' (default), `warn', or `error').</dd> 
<dt>--log-progress=VALUE</dt> 
<dd>Enable (true) or disable (false) progress logging. Setting this to auto will enable progress logging on the console and disable it if the output is redirected to a file. Default: true.</dd> 
<dt>--log-sql</dt> 
<dd>Enable logging of SQL commands for debugging.</dd> 
<dt>--log-sql-data</dt> 
<dd>Enable logging of all data added to the database. This will write out a huge amount of data! For debugging.</dd> 
<dt>-v, --verbose</dt> 
<dd>Same as --log-level=debug.</dd>
</dl> <h2>DATABASE OPTIONS</h2>
<dl> 
<dt>-d, --database=NAME</dt> 
<dd>The name of the PostgreSQL database to connect to. If this parameter contains an = sign or starts with a valid URI prefix (postgresql:// or postgres://), it is treated as a conninfo string. See the PostgreSQL manual for details.</dd> 
<dt>-U, --username=NAME, --user=NAME</dt> 
<dd>Postgresql user name.</dd> 
<dt>-W, --password</dt> 
<dd>Force password prompt.</dd> 
<dt>-H, --host=HOSTNAME</dt> 
<dd>Database server hostname or unix domain socket location.</dd> 
<dt>-P, --port=PORT</dt> 
<dd>Database server port.</dd> 
<dt>--schema=SCHEMA</dt> 
<dd>Default for various schema settings throughout osm2pgsql (default: public). The schema must exist in the database and be writable by the database user.</dd>
</dl> <h2>INPUT OPTIONS</h2>
<dl> 
<dt>-r, --input-reader=FORMAT</dt> 
<dd>Select format of the input file. Available choices are <b>auto</b> (default) for autodetecting the format, <b>xml</b> for OSM XML format files, <b>o5m</b> for o5m formatted files and <b>pbf</b> for OSM PBF binary format.</dd> 
<dt>-b, --bbox=MINLON,MINLAT,MAXLON,MAXLAT</dt> 
<dd>Apply a bounding box filter on the imported data. Example: <b>--bbox</b> <b>-0.5,51.25,0.5,51.75</b></dd>
</dl> <h2>MIDDLE OPTIONS</h2>
<dl> 
<dt>-i, --tablespace-index=TABLESPC</dt> 
<dd>Store all indexes in the PostgreSQL tablespace TABLESPC. This option also affects the tables created by the pgsql output. This option is deprecated. Use the --tablespace-slim-index and/or --tablespace-main-index options instead.</dd> 
<dt>--tablespace-slim-data=TABLESPC</dt> 
<dd>Store the slim mode tables in the given tablespace.</dd> 
<dt>--tablespace-slim-index=TABLESPC</dt> 
<dd>Store the indexes of the slim mode tables in the given tablespace.</dd> 
<dt>-p, --prefix=PREFIX</dt> 
<dd>Prefix for table names (default: planet_osm).</dd> 
<dt>-s, --slim</dt> 
<dd>Store temporary data in the database. Without this mode, all temporary data is stored in RAM and if you do not have enough the import will not work successfully. With slim mode, you should be able to import the data even on a system with limited RAM, although if you do not have enough RAM to cache at least all of the nodes, the time to import the data will likely be greatly increased.</dd> 
<dt>--drop</dt> 
<dd>Drop the slim mode tables from the database and the flat node file once the import is complete. This can greatly reduce the size of the database, as the slim mode tables typically are the same size, if not slightly bigger than the main tables. It does not, however, reduce the maximum spike of disk usage during import. It can furthermore increase the import speed, as no indexes need to be created for the slim mode tables, which (depending on hardware) can nearly halve import time. Slim mode tables however have to be persistent if you want to be able to update your database, as these tables are needed for diff processing.</dd> 
<dt>-C, --cache=NUM</dt> 
<dd>Only for slim mode: Use up to <b>NUM</b> MB of RAM for caching nodes. Giving osm2pgsql sufficient cache to store all imported nodes typically greatly increases the speed of the import. Each cached node requires 8 bytes of cache, plus about 10% - 30% overhead. As a rule of thumb, give a bit more than the size of the import file in PBF format. If the RAM is not big enough, use about 75% of memory. Make sure to leave enough RAM for PostgreSQL. It needs at least the amount of shared_buffers given in its configuration. Defaults to 800.</dd> 
<dt>-x, --extra-attributes</dt> 
<dd>Include attributes of each object in the middle tables and make them available to the outputs. Attributes are: user name, user id, changeset id, timestamp and version.</dd> 
<dt>-F, --flat-nodes=FILENAME</dt> 
<dd>Use a file on disk to store node locations instead of storing them in memory (in non-slim mode) or in the database (in slim mode). This is much more efficient than storing the data in the database. Storing the node information for the full planet requires more than 500GB in PostgreSQL, the same data is stored in “only” 90GB using the flat-nodes mode. This can also increase the speed of applying diff files. This option activates the flat-nodes mode and specifies the location of the database file. It is a single large file. This mode is only recommended for full planet imports as it doesn’t work well with small imports. The default is disabled. The file will stay on disk after import, use --drop to remove it (but you can’t do updates then).</dd> 
<dt>--middle-schema=SCHEMA</dt> 
<dd>Use PostgreSQL schema SCHEMA for all tables, indexes, and functions in the middle. The schema must exist in the database and be writable by the database user. By default the schema set with --schema is used, or public if that is not set.</dd> 
<dt>--middle-with-nodes</dt> 
<dd>When a flat nodes file is used, nodes are not stored in the database. Use this option to force storing nodes with tags in the database, too.</dd>
</dl> <h2>OUTPUT OPTIONS</h2>
<dl> 
<dt>-O, --output=OUTPUT</dt> 
<dd>Specifies the output to use. Currently osm2pgsql supports <b>pgsql</b>, <b>flex</b>, and <b>null</b>. <b>pgsql</b> is the default output still available for backwards compatibility. New setups should use the <b>flex</b> output which allows for a much more flexible configuration. The <b>null</b> output does not write anything and is only useful for testing or with <b>--slim</b> for creating slim tables.</dd> 
<dt>-S, --style=FILE</dt> 
<dd>The style file. This specifies how the data is imported into the database, its format depends on the output. (For the <b>pgsql</b> output, the default is /usr/share/osm2pgsql/default.style, for other outputs there is no default.)</dd>
</dl> <h2>PGSQL OUTPUT OPTIONS</h2>
<dl> 
<dt>--tablespace-main-data=TABLESPC</dt> 
<dd>Store the data tables in the PostgreSQL tablespace TABLESPC.</dd> 
<dt>--tablespace-main-index=TABLESPC</dt> 
<dd>Store the indexes in the PostgreSQL tablespace TABLESPC.</dd> 
<dt>--latlong</dt> 
<dd>Store coordinates in degrees of latitude &amp; longitude.</dd> 
<dt>-m, --merc</dt> 
<dd>Store coordinates in Spherical Mercator (Web Mercator, EPSG:3857) (the default).</dd> 
<dt>-E, --proj=SRID</dt> 
<dd>Use projection EPSG:SRID.</dd> 
<dt>-p, --prefix=PREFIX</dt> 
<dd>Prefix for table names (default: planet_osm). This option affects the middle as well as the pgsql output table names.</dd> 
<dt>--tag-transform-script=SCRIPT</dt> 
<dd>Specify a Lua script to handle tag filtering and normalisation. The script contains callback functions for nodes, ways and relations, which each take a set of tags and returns a transformed, filtered set of tags which are then written to the database.</dd> 
<dt>-x, --extra-attributes</dt> 
<dd>Include attributes (user name, user id, changeset id, timestamp and version). This also requires additional entries in your style file.</dd> 
<dt>-k, --hstore</dt> 
<dd>Add tags without column to an additional hstore (key/value) column in the database tables.</dd> 
<dt>-j, --hstore-all</dt> 
<dd>Add all tags to an additional hstore (key/value) column in the database tables.</dd> 
<dt>-z, --hstore-column=PREFIX</dt> 
<dd>Add an additional hstore (key/value) column named PREFIX containing all tags that have a key starting with PREFIX, eg \--hstore-column &quot;name:&quot; will produce an extra hstore column that contains all name:xx tags.</dd> 
<dt>--hstore-match-only</dt> 
<dd>Only keep objects that have a value in at least one of the non-hstore columns.</dd> 
<dt>--hstore-add-index</dt> 
<dd>Create indexes for all hstore columns after import.</dd> 
<dt>-G, --multi-geometry</dt> 
<dd>Normally osm2pgsql splits multi-part geometries into separate database rows per part. A single OSM object can therefore use several rows in the output tables. With this option, osm2pgsql instead generates multi-geometry features in the PostgreSQL tables.</dd> 
<dt>-K, --keep-coastlines</dt> 
<dd>Keep coastline data rather than filtering it out. By default objects tagged natural=coastline will be discarded based on the assumption that Shapefiles generated by OSMCoastline (https://osmdata.openstreetmap.de/) will be used for the coastline data.</dd> 
<dt>--reproject-area</dt> 
<dd>Compute area column using spherical mercator coordinates even if a different projection is used for the geometries.</dd> 
<dt>--output-pgsql-schema=SCHEMA</dt> 
<dd>Use PostgreSQL schema SCHEMA for all tables, indexes, and functions in the pgsql output. The schema must exist in the database and be writable by the database user. By default the schema set with --schema is used, or public if that is not set.</dd>
</dl> <h2>EXPIRE OPTIONS</h2>
<dl> 
<dt>-e, --expire-tiles=[MIN_ZOOM-]MAX-ZOOM</dt> 
<dd>Create a tile expiry list.</dd> 
<dt>-o, --expire-output=FILENAME</dt> 
<dd>Output file name for expired tiles list.</dd> 
<dt>--expire-bbox-size=SIZE</dt> 
<dd>Max size for a polygon to expire the whole polygon, not just the boundary.</dd>
</dl> <h2>ADVANCED OPTIONS</h2>
<dl> 
<dt>-I, --disable-parallel-indexing</dt> 
<dd>Disable parallel clustering and index building on all tables, build one index after the other.</dd> 
<dt>--number-processes=THREADS</dt> 
<dd>Specifies the number of parallel threads used for certain operations.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="https://osm2pgsql.org">osm2pgsql website</a></dd> 
<dt>•</dt> 
<dd><a href="https://osm2pgsql.org/doc/manual.html">osm2pgsql manual</a></dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/1-postgres/">postgres</a></b>(1)</dd> 
<dt>•</dt> 
<dd><b>osmcoastline</b>(1)</dd>
</dl>
