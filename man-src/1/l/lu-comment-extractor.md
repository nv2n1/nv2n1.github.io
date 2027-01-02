---
title: "lu-comment-extractor(1)"
name: "lu-comment-extractor"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lu-comment-extractor/"
description: "lu-comment-extractor – extract comments from source code files"
---

<p>lu-comment-extractor – extract comments from source code files</p> <h2>SYNOPSIS</h2>
<pre><code>lu-comment-extractor [OPTION]... FILE</code></pre><h2>DESCRIPTION</h2>
<p>Show the topmost comments of source files (using GNU Source Highlight.)</p>
<dl> 
<dt><b>-f</b>, <b>--full</b></dt> 
<dd>instead of showing topmost comments, show them all</dd> 
<dt><b>-s</b>, <b>--style</b> NAME</dt> 
<dd>parse comments in the style of NAME</dd> 
<dt><b>--stats</b></dt> 
<dd>also show starting and ending byte positions</dd>
</dl>
<p><b>-O</b>, <b>--output</b> FILE dump comments to FILE instead of stdout</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>display version information and exit</dd>
</dl>
<p>Style NAME can be one of &quot;c, c++, javascript, shell, scheme, texinfo, latex, m4, haskell, groff, gettext, fortran, pascal&quot;. &quot;c&quot; is the default.</p>
<p><b>--stats</b> produces a terminating line showing the source row, source column, along with the destination row, destination column of the detected comments.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;http://sv.nongnu.org/bugs/?group=licenseutils&gt;.</p>
