---
title: "opendkim-gengraphs(8)"
name: "opendkim-gengraphs"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendkim-gengraphs/"
description: "opendkim-gengraphs – OpenDKIM statistics graph generation tool"
---

<p><b>opendkim-gengraphs</b> - OpenDKIM statistics graph generation tool</p> <h2>SYNOPSIS</h2>
<pre><code>opendkim-gengraphs [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendkim-gengraphs collates data accumulated by the OpenDKIM statistics</b> feature into an HTML report including graphs about the daily behaviour of specific domains of interest.</p>
<p>Requires access to <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1).</b></p> <h2>OPTIONS</h2>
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
<dt><i>--domain={ domain | file }</i></dt> 
<dd>Adds the named <i>domain,</i> or domains extracted from the named <i>file,</i> to the set of domains for which a graph should be generated. Strings that start with &quot;/&quot; or &quot;./&quot; are assumed to be files from which domain naems should be read.</dd> 
<dt><i>--help</i></dt> 
<dd>Prints a usage message and exits.</dd> 
<dt><i>--nocircles</i></dt> 
<dd>Prevents the script from requesting circles in graphs to show point magnitude (also known as a bubble graph) for installations that have versions of <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1)</b> that don't support it.</dd> 
<dt><i>--nounsigned</i></dt> 
<dd>Suppresses generation of a graph for unsigned mail.</dd> 
<dt><i>--output=file</i></dt> 
<dd>Writes an HTML report to the specified <i>file.</i> Graphs will be generated in the same directory.</dd> 
<dt><i>--verbose</i></dt> 
<dd>Requests verbose output.</dd> 
<dt><i>--version</i></dt> 
<dd>Prints version number and exits.</dd>
</dl> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendkim-gengraphs</i> that shipped with version 2.11.0 of <i>OpenDKIM.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011, 2012, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendkim(8),</i> <i>opendkim-importstats(8)</i></p>
<p>RFC6376 - DomainKeys Identified Mail</p>
