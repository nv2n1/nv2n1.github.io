---
title: "yat2m(1)"
name: "yat2m"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yat2m/"
description: "yat2m – Yet Another Texinfo to Man Converter 1.38"
---

<p>yat2m – Yet Another Texinfo to Man Converter 1.38</p> <h2>SYNOPSIS</h2>
<pre><code>yat2m [OPTION] [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Extract man pages from a Texinfo source.</p>
<dl> 
<dt><b>--source</b> NAME</dt> 
<dd>use NAME as source field</dd>
</dl>
<p><b>--release</b> STRING use STRING as the release field</p>
<dl> 
<dt><b>--date</b> EPOCH</dt> 
<dd>use EPOCH as publication date</dd> 
<dt><b>--store</b></dt> 
<dd>write output using @manpage name</dd> 
<dt><b>--select</b> NAME</dt> 
<dd>only output pages with @manpage NAME</dd> 
<dt><b>--verbose</b></dt> 
<dd>enable extra informational output</dd> 
<dt><b>--debug</b></dt> 
<dd>enable additional debug output</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-I</b> DIR</dt> 
<dd>also search in include DIR</dd> 
<dt><b>-D</b> gpgone</dt> 
<dd>the only usable define</dd>
</dl>
<p>With no FILE, or when FILE is -, read standard input.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://bugs.gnupg.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2017 g10 Code GmbH This program comes with ABSOLUTELY NO WARRANTY. <br/> This is free software, and you are welcome to redistribute it under certain conditions. See /usr/share/doc/libgpg-error-dev/copyright for details.</p>
