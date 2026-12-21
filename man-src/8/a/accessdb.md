---
title: "accessdb(8)"
name: "accessdb"
section: "8"
letter: "a"
url: "/docs/linux/man/8-accessdb/"
description: "accessdb – dumps the content of a man-db database in a human readable format"
---

<p>accessdb – dumps the content of a man-db database in a human readable format</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/accessdb [-d?V]
    [&lt;index-file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>accessdb</b> will output the data contained within a man-db database in a human readable form. By default, it will dump the data from <b>/var/cache/man/index.&lt;db-type&gt;,</b> where &lt;db-type&gt; is dependent on the database library in use.</p>
<p>Supplying an argument to accessdb will override this default.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debugging information.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>AUTHOR</h2>
<pre>Wilf. (G.Wilford@ee.surrey.ac.uk).
Fabrizio Polacco (fpolacco@debian.org).
Colin Watson (cjwatson@debian.org).</pre> <h2>BUGS</h2>
<p>https://gitlab.com/man-db/man-db/-/issues <br/> https://savannah.nongnu.org/bugs/?group=man-db</p>
