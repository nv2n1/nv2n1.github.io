---
title: "opendmarc-import(8)"
name: "opendmarc-import"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendmarc-import/"
description: "opendmarc-import – OpenDMARC aggregate report data import tool"
---

<p><b>opendmarc-import</b> - OpenDMARC aggregate report data import tool</p> <h2>SYNOPSIS</h2>
<pre><code>opendmarc-import [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendmarc-import</b> reads per-message data recorded by an instance of <b>opendmarc(8)</b> and inserts it into an SQL database, for later use by <b>opendmarc-reports(8)</b> to generate aggregate reports.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>--dbhost=hostname</i></dt> 
<dd>Specifies the hostname on which the SQL server is running. Defaults to the value of the environment variable OPENDMARC_DBHOST, or &quot;localhost&quot; if the environment variable is not set.</dd> 
<dt><i>--dbname=name</i></dt> 
<dd>Specifies the SQL database name to be accessed. Defaults to the value of the environment variable OPENDMARC_DB, or &quot;opendmarc&quot; if the environment variable is not set.</dd> 
<dt><i>--dbpasswd=password</i></dt> 
<dd>Specifies the password for the SQL database to be accessed. Defaults to the value of the environment variable OPENDMARC_PASSWORD, or &quot;opendmarc&quot; if the environment variable is not set.</dd> 
<dt><i>--dbport=port</i></dt> 
<dd>Specifies the TCP port on which the SQL server is expected to be listening. Defaults to the value of the environment variable OPENDMARC_PORT, or 3306 if the environment variable is not set.</dd> 
<dt><i>--dbuser=user</i></dt> 
<dd>Specifies the SQL user to be used to access the database. Defaults to the value of the environment variable OPENDMARC_USER, or &quot;opendmarc&quot; if the environment variable is not set.</dd> 
<dt><i>--help</i></dt> 
<dd>Prints a help message and terminates.</dd> 
<dt><i>--input=file</i></dt> 
<dd>Reads from the named file instead of from standard input (the default).</dd> 
<dt><i>--verbose</i></dt> 
<dd>Increase the amount of verbosity written to standard output.</dd> 
<dt><i>--version</i></dt> 
<dd>Print version number and exit.</dd>
</dl> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendmarc-import</i> that shipped with version 1.4.2 of <i>OpenDMARC.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendmarc(8),</i> <i>opendmarc.conf(5)</i> <i>opendmarc-reports(8)</i></p>
