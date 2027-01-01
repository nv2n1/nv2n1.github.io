---
title: "osm2pgsql-gen(1)"
name: "osm2pgsql-gen"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osm2pgsql-gen/"
description: "osm2pgsql-gen – Generalize OpenStreetMap data - EXPERIMENTAL!"
---

<p>osm2pgsql-gen – Generalize OpenStreetMap data - EXPERIMENTAL!</p> <h2>SYNOPSIS</h2>
<pre><code>osm2pgsql-gen [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>THIS PROGRAM IS EXPERIMENTAL AND MIGHT CHANGE WITHOUT NOTICE!</p>
<p><b>osm2pgsql-gen</b> reads data imported by <b>osm2pgsql</b> from the database, performs various generalization steps specified by a Lua config file and writes the data back to the database. It is used in conjunction with and after <b>osm2pgsql</b> and reads the same config file.</p>
<p>This man page can only cover some of the basics and describe the command line options. See the <a href="https://osm2pgsql.org/doc/manual.html#generalization">Generalization chapter in the osm2pgsql Manual</a> for more information.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (--). Mandatory arguments to long options are mandatory for short options too.</p> <h2>MAIN OPTIONS</h2>
<dl> 
<dt>-a, --append</dt> 
<dd>Run in append mode. The default is to run in create mode.</dd> 
<dt>-S, --style=FILE</dt> 
<dd>The Lua config file. Same as for <b>osm2pgsql</b>. Usually not required because it is read from the osm2pgsql_properties table.</dd> 
<dt>-j, -jobs=NUM</dt> 
<dd>Specifies the number of parallel threads used for certain operations. Setting this to the number of available CPU cores is a reasonable starting point. Minimum value and default is 1, maximum value is 256.</dd>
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
<dt>--log-sql</dt> 
<dd>Enable logging of SQL commands for debugging.</dd>
</dl> <h2>DATABASE OPTIONS</h2>
<dl> 
<dt>-d, --database=NAME</dt> 
<dd>The name of the PostgreSQL database to connect to. If this parameter contains an = sign or starts with a valid URI prefix (postgresql:// or postgres://), it is treated as a conninfo string. See the PostgreSQL manual for details.</dd> 
<dt>-U, --username=NAME</dt> 
<dd>Postgresql user name.</dd> 
<dt>-W, --password</dt> 
<dd>Force password prompt.</dd> 
<dt>-H, --host=HOSTNAME</dt> 
<dd>Database server hostname or unix domain socket location.</dd> 
<dt>-P, --port=PORT</dt> 
<dd>Database server port.</dd> 
<dt>--schema=SCHEMA</dt> 
<dd>Default for various schema settings throughout osm2pgsql-gen (default: public). The schema must exist in the database and be writable by the database user. It must be the same as used with osm2pgsql.</dd> 
<dt>--middle-schema=SCHEMA</dt> 
<dd>Database schema where the osm2pgsql_properties table is to be found. Default set with --schema. Set to the same value as on the osm2pgsql command line.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="https://osm2pgsql.org">osm2pgsql website</a></dd> 
<dt>•</dt> 
<dd><a href="https://osm2pgsql.org/doc/manual.html">osm2pgsql manual</a></dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/1-postgres/">postgres</a></b>(1)</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/1-osm2pgsql/">osm2pgsql</a></b>(1)</dd>
</dl>
