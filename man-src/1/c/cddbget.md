---
title: "cddbget(1)"
name: "cddbget"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cddbget/"
description: "cddbget – gets CDDB info of a CD"
---

<p>cddbget – gets CDDB info of a CD</p> <h2>SYNOPSIS</h2>
<pre><code>cddbget [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cddbget</b> script can be used to get CDDB info of a CD. It can handle several output formats.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>no argument</b></dt> 
<dd>gets CDDB info of CD in your drive</dd> 
<dt><b>-c</b></dt> 
<dd>device (other than default device)</dd> 
<dt><b>-o</b></dt> 
<dd>offline mode - just stores CD info</dd> 
<dt><b>-d</b></dt> 
<dd>output in xmcd format</dd> 
<dt><b>-s</b></dt> 
<dd>save in xmcd format</dd> 
<dt><b>-i</b></dt> 
<dd>db. one of: mysql, pg, oracle, sqlite</dd> 
<dt><b>-O</b></dt> 
<dd>overwrite file or db</dd> 
<dt><b>-t</b></dt> 
<dd>output toc</dd> 
<dt><b>-l</b></dt> 
<dd>output lame command</dd> 
<dt><b>-f</b></dt> 
<dd>http mode (e.g. through firewalls)</dd> 
<dt><b>-F</b></dt> 
<dd>some stateful firewalls/http proxies need additional newlines</dd> 
<dt><b>-g</b></dt> 
<dd>get CDDB info for stored CDs</dd> 
<dt><b>-I</b></dt> 
<dd>non interactive mode</dd> 
<dt><b>-H</b></dt> 
<dd>CDDB hostname</dd> 
<dt><b>-C</b></dt> 
<dd>use local cache</dd> 
<dt><b>-R</b></dt> 
<dd>readonly cache</dd> 
<dt><b>-G</b></dt> 
<dd>cache has not the diskid as filenames (much slower)</dd> 
<dt><b>-P</b></dt> 
<dd>cache path (default: /tmp/xmcd)</dd> 
<dt><b>-D</b></dt> 
<dd>put CDDB_get in debug mode</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>CDDB_get</b>(3pm).</p> <h2>AUTHOR</h2>
<p>CDDB_get was written by Armin Obersteiner &lt;armin@xos.net&gt;.</p>
<p>This manual page was written by Lucas Wall &lt;lwall@debian.org&gt;, for the Debian project (but may be used by others).</p>
