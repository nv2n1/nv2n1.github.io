---
title: "opendmarc-params(8)"
name: "opendmarc-params"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendmarc-params/"
description: "opendmarc-params – OpenDMARC reporting parameters setup tool"
---

<p><b>opendmarc-params</b> - OpenDMARC reporting parameters setup tool</p> <h2>SYNOPSIS</h2>
<pre><code>opendmarc-params [options] domain</code></pre><h2>DESCRIPTION</h2>
<p><b>opendmarc-params</b> records a specific reporting address for aggregate reports about the named <i>domain</i> and flags it as &quot;locked&quot; in the reporting requests database. This is done to allow an administrator to force generation of reports and have them sent to a specific address regardless of what data may (or may not) be found in the DNS for the named domain.</p> <h2>OPTIONS</h2>
<dl> 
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
<dt><i>--help</i></dt> 
<dd>Prints a usage message and exits.</dd> 
<dt><i>--rua=string</i></dt> 
<dd>Sets the reporting URI for the named <i>domain</i> to the specified <i>string.</i></dd> 
<dt><i>--unlock</i></dt> 
<dd>Unlocks the record for the named <i>domain.</i></dd> 
<dt><i>--verbose</i></dt> 
<dd>Requests verbose output.</dd> 
<dt><i>--version</i></dt> 
<dd>Prints version number and exits.</dd>
</dl> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendmarc-params</i> that shipped with version 1.4.2 of <i>OpenDMARC.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendmarc(8),</i> <i>opendmarc-import(8),</i> <i>opendmarc-reports(8)</i></p>
