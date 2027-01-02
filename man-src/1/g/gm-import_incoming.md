---
title: "gm-import_incoming(1)"
name: "gm-import_incoming"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gm-import_incoming/"
description: "gm-import_incoming – a script to import a file into the INCOMING area of a GNUmed database."
---

<p><b>gm-import_incoming</b> - a script to import a file into the INCOMING area of a GNUmed database.</p>

 <h2>SYNOPSIS</h2>
<pre><code>gm-import_incoming [-h|?] [--help] [--local-import] --file2import=FILE --data-type=TYPE --user=USER [--host=HOST] [--port=PORT]</code></pre><h2>DESCRIPTION</h2>
<p><b>gm-import_incoming</b> is a script for importing a file into the GNUmed database area where incoming files are stored which have not been linked to any patient. A type is associated with the data for easier recognition.</p>
<p>This script can be used to import for later processing fax images, lab data, referral letters, and similar data which electronically arrives on your system.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help, -h, -?</b></dt> 
<dd>Show a help screen.</dd> 
<dt><b>--local-import</b></dt> 
<dd>At startup adjust the PYTHONPATH such that the GNUmed client is run from a local copy of the source tree (say, an unpacked tarball) rather than from a proper system-wide installation.</dd> 
<dt><b>--file2import=FILE</b></dt> 
<dd>This is the file to be imported into GNUmed. <p>Successfully imported files are renamed to FILE.imported within the directory in which FILE resides.</p> </dd> 
<dt><b>--data-type=TYPE</b></dt> 
<dd>A short moniker, say, a word or two, used to describe the data in FILE to the user when viewed inside GNUmed. <p>The actual content of TYPE is only limited by the execution environment (locale, encoding, ...) of gm-import_incoming. GNUmed does not need to understand what TYPE means to the user.</p> </dd> 
<dt><b>--user=USER</b></dt> 
<dd>The PostgreSQL user to be used for connecting to the database. <p>Note that this must currently be a GNUmed staff account. It will also work with the cluster superuser (usually &quot;postgres&quot;) or the GNUmed database owner (typically &quot;gm-dbo&quot;) but using these in production is <b>strongly</b> discouraged for data security reasons.</p> </dd> 
<dt><b>--host=HOST</b></dt> 
<dd>The hostname of the machine PostgreSQL is running on, if required. <p>If this option is not used (or set to an empty string) it will default to connecting over UNIX domain sockets.</p> </dd> 
<dt><b>--port=PORT</b></dt> 
<dd>The port PostgreSQL is listening on. Default PostgreSQL installations listen on port 5432.</dd>
</dl>
<p>There are no options for database name or password.</p>
<p>The script uses the default database name of the GNUmed version the script is released with thereby assuring data does not get imported into an older database following an upgrade.</p>
<p>If a password is needed (that is, if TRUST, IDENT, or PEER authentication is not in use) it must be supplied by either setting the $PGPASSFILE environment variable or using a standard ~/.pgpass file.</p>

 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PGPASSFILE</b></dt> 

</dl>
<p>	http://www.postgresql.org/docs/devel/static/libpq-pgpass.html</p>
 <h2>FILES</h2>
<p><b>~/.pgpass</b></p>
<p>	http://www.postgresql.org/docs/devel/static/libpq-pgpass.html</p>

 <h2>SEE ALSO</h2>
<dl> 
<dt><b>http://wiki.gnumed.de</b></dt> 
<dd>Detailed Wiki-style documentation</dd> 
<dt><b>/usr/share/doc/gnumed/</b></dt> 
<dd>Local documentation</dd> 
<dt><b>man -k gm-*</b></dt> 
<dd>List man pages on gm-* commands.</dd>
</dl>
