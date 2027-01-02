---
title: "json_verify(1)"
name: "json_verify"
section: "1"
letter: "j"
url: "/docs/linux/man/1-json_verify/"
description: "json_verify – A simple json verification tool."
---

<p>json_verify – A simple json verification tool.</p> <h2>SYNOPSIS</h2>
<pre><code>json_verify [options] &lt; input-file</code></pre><h2>DESCRIPTION</h2>
<p>json_verify reads json data from standard input. It returns success (zero result) if the input file is valid, and failure (nonzero result) otherwise.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>allow comments</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode</dd> 
<dt><b>-s</b></dt> 
<dd>verify a stream of multiple json entities</dd> 
<dt><b>-u</b></dt> 
<dd>allow invalid utf8 inside strings</dd>
</dl> <h2>AUTHORS</h2>
<p>Lloyd Hilaiel &lt;me@lloyd.io&gt;</p>
<p>This manual page was written by John Stamp &lt;jstamp@users.sourceforge.net&gt;. Permission is granted to redistribute, use, and/or modify this document under the same terms as json_verify itself.</p>
