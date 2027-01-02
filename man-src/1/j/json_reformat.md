---
title: "json_reformat(1)"
name: "json_reformat"
section: "1"
letter: "j"
url: "/docs/linux/man/1-json_reformat/"
description: "json_reformat – A simple json reformatting tool"
---

<p>json_reformat – A simple json reformatting tool</p> <h2>SYNOPSIS</h2>
<pre><code>json_reformat [options] &lt; input-file [&gt; output-file]</code></pre><h2>DESCRIPTION</h2>
<p>json_reformat reads json data from standard input and sends formatted data to standard output. It attempts to format for readability by default and returns success (zero result) if the input file is valid, and failure (nonzero result) otherwise.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b></dt> 
<dd>escape any forward slashes (for embedding in HTML)</dd> 
<dt><b>-m</b></dt> 
<dd>minimize json rather than beautify</dd> 
<dt><b>-s</b></dt> 
<dd>reformat a stream of multiple json entities</dd> 
<dt><b>-u</b></dt> 
<dd>allow invalid UTF8 inside strings during parsing</dd>
</dl> <h2>AUTHORS</h2>
<p>Lloyd Hilaiel &lt;me@lloyd.io&gt;</p>
<p>This manual page was written by John Stamp &lt;jstamp@users.sourceforge.net&gt;. Permission is granted to redistribute, use, and/or modify this document under the same terms as json_reformat itself.</p>
