---
title: "firehol-version(5)"
name: "firehol-version"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-version/"
description: "firehol-version – set version number of configuration file"
---

<p>firehol-version – set version number of configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>version 6</code></pre><h2>DESCRIPTION</h2>
<p>The version helper command states the configuration file version.</p>
<p>If the value passed is newer than the running version of FireHOL supports, FireHOL will not run.</p>
<p>You do not have to specify a version number for a configuration file, but by doing so you will prevent FireHOL trying to process a file which it cannot handle.</p>
<p>The value that FireHOL expects is increased every time that the configuration file format changes.</p> <p><b>Note</b></p>
<p>If you pass version 5 to FireHOL, it will disable IPv6 support and warn you that you must update your configuration.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
