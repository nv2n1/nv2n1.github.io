---
title: "opendkim-importstats(8)"
name: "opendkim-importstats"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendkim-importstats/"
description: "opendkim-importstats – OpenDKIM statistics import tool"
---

<p><b>opendkim-importstats</b> - OpenDKIM statistics import tool</p> <h2>SYNOPSIS</h2>
<pre><code>opendkim-importstats [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendkim-importstats</b> imports collected OpenDKIM operational statistics into an SQL database. Statistics are collected by the <i>opendkim(8)</i> filter into a local file and can be output in a tabulated format by the <i>opendkim-stats(8)</i> tool. See their respective manual pages for further information.</p>
<p>The same file is used as the input to this program, which processes it for insertion into an SQL database. The data are expected on standard input.</p> <h2>OPTIONS</h2>
<p>Long option names may be available depending on the compile-time environment for the tool.</p>

<dl> 
<dt><i>-d name</i></dt> 
<dd>(or --dbname=name) Specifies the name of the SQL database into which records should be imported. The default is <i>opendkim.</i></dd> 
<dt><i>-E</i></dt> 
<dd>Abort on certain errors, such as unknown input record types, improper field counts, etc., rather than continuing.</dd> 
<dt><i>-F</i></dt> 
<dd>When a malformed line is detected in the input, write the parsed data to standard error.</dd> 
<dt><i>-h host</i></dt> 
<dd>(or --dbhost=host) Names the host to which an SQL connection should be made. The default is &quot;localhost&quot;.</dd> 
<dt><i>-m</i></dt> 
<dd>Input is in the form of an email message, so do not start processing input until a blank line is encountered.</dd> 
<dt><i>-P port</i></dt> 
<dd>(or --dbport=port) Names the port to which an SQL connection should be made. The default is determined by the scheme in use (see below).</dd> 
<dt><i>-p password</i></dt> 
<dd>(or --dbpasswd=password) Specifies the password that should be used to authenticate to the SQL database. The default is no password.</dd> 
<dt><i>-r</i></dt> 
<dd>Don't automatically add unknown reporters to the database.</dd> 
<dt><i>-S</i></dt> 
<dd>Don't skip duplicate message records and their associated signatures.</dd> 
<dt><i>-s scheme</i></dt> 
<dd>(or --dbscheme=scheme) Specifies the SQL scheme (backend) to be used to access the SQL database database. The default is &quot;yes&quot;.</dd> 
<dt><i>-u user</i></dt> 
<dd>(or --dbuser=user) Specifies the user that should be used to authenticate to the SQL database. The default is <i>opendkim.</i></dd> 
<dt><i>-v</i></dt> 
<dd>Increase verbosity of the output.</dd> 
<dt><i>-x</i></dt> 
<dd>Apply schema extension records.</dd>
</dl> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendkim-importstats</i> that shipped with version 2.11.0 of <i>OpenDKIM.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010-2012, 2015, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendkim(8),</i> <i>opendkim.conf(5)</i></p>
<p>RFC6376 - DomainKeys Identified Mail</p>
