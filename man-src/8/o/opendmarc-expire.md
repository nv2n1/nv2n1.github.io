---
title: "opendmarc-expire(8)"
name: "opendmarc-expire"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendmarc-expire/"
description: "opendmarc-expire – OpenDMARC history data expiration tool"
---

<p><b>opendmarc-expire</b> - OpenDMARC history data expiration tool</p> <h2>SYNOPSIS</h2>
<pre><code>opendmarc-expire [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendmarc-expire</b> expires old records from the database that is part of the OpenDMARC aggregate reporting feature.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>--alltables</i></dt> 
<dd>Expire records in all tables rather than only the large ones.</dd> 
<dt><i>--dbhost=host</i></dt> 
<dd>Attempts to connect to the database server on the named <i>host.</i> The default is &quot;localhost&quot;.</dd> 
<dt><i>--dbname=name</i></dt> 
<dd>Requests a connection to the database called <i>name.</i> The default is &quot;opendmarc&quot;.</dd> 
<dt><i>--dbpasswd=password</i></dt> 
<dd>Attempts to authenticate to the database server using the specified <i>password.</i> The default is &quot;opendmarc&quot;.</dd> 
<dt><i>--dbport=port</i></dt> 
<dd>Tries to connect to the database at the specified TCP <i>port.</i> The default is 3306.</dd> 
<dt><i>--dbuser=user</i></dt> 
<dd>Attempts to authenticate to the database server as the specified <i>user.</i> The default is &quot;opendmarc&quot;.</dd> 
<dt><i>--expire=days</i></dt> 
<dd>Indicates the number of days of data to keep. The default is 180.</dd> 
<dt><i>--help</i></dt> 
<dd>Prints a usage message and exits.</dd> 
<dt><i>--verbose</i></dt> 
<dd>Requests verbose output.</dd> 
<dt><i>--version</i></dt> 
<dd>Prints version number and exits.</dd>
</dl> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendmarc-expire</i> that shipped with version 1.4.2 of <i>OpenDMARC.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012, 2014, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendmarc(8),</i> <i>opendmarc-import(8)</i></p>
