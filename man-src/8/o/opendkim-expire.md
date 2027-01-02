---
title: "opendkim-expire(8)"
name: "opendkim-expire"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendkim-expire/"
description: "opendkim-expire – OpenDKIM statistics data expiration tool"
---

<p><b>opendkim-expire</b> - OpenDKIM statistics data expiration tool</p> <h2>SYNOPSIS</h2>
<pre><code>opendkim-expire [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendkim-expire</b> expires old records from the database that is part of the OpenDKIM statistics feature.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>--dbhost=host</i></dt> 
<dd>Attempts to connect to the database server on the named <i>host.</i> The default is &quot;localhost&quot;.</dd> 
<dt><i>--dbname=name</i></dt> 
<dd>Requests a connection to the database called <i>name.</i> The default is &quot;opendkim&quot;.</dd> 
<dt><i>--dbpasswd=password</i></dt> 
<dd>Attempts to authenticate to the database server using the specified <i>password.</i> The default is &quot;opendkim&quot;.</dd> 
<dt><i>--dbport=port</i></dt> 
<dd>Tries to connect to the database at the specified TCP <i>port.</i> The default is 3306.</dd> 
<dt><i>--dbuser=user</i></dt> 
<dd>Attempts to authenticate to the database server as the specified <i>user.</i> The default is &quot;opendkim&quot;.</dd> 
<dt><i>--expire=days</i></dt> 
<dd>Indicates the number of days of data to keep. The default is 180.</dd> 
<dt><i>--help</i></dt> 
<dd>Prints a usage message and exits.</dd> 
<dt><i>--verbose</i></dt> 
<dd>Requests verbose output.</dd> 
<dt><i>--version</i></dt> 
<dd>Prints version number and exits.</dd>
</dl> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendkim-expire</i> that shipped with version 2.11.0 of <i>OpenDKIM.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011, 2012, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendkim(8),</i> <i>opendkim-importstats(8)</i></p>
<p>RFC6376 - DomainKeys Identified Mail</p>
