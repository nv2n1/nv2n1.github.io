---
title: "zrio(1)"
name: "zrio"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zrio/"
description: "zrio – maqview tool to make index for gz-file"
---

<p>zrio – maqview tool to make index for gz-file</p> <h2>SYNOPSIS</h2>
<p>zrio make &lt;gz-file&gt; [&lt;index level&gt;]</p><p>zrio use &lt;gz-file&gt; &lt;offset&gt;[&lt;offlen&gt;]</p><h2>DESCRIPTION</h2>
<dl> 
<dt>make index for gz-file,index filename will be &lt;gz-file&gt;.idx</dt> 

<dd>each level increasing the time for search whist decreasing the size of index</dd> 
 
<dd>level: default 1024, 1/1024 of source file</dd> 
 
<dd>level: 512, 1/512 of source file</dd> 
 
<dd>level: ...</dd></dl>
<dl> 
<dt>use index &lt;gz-file&gt;.idx, exact from offset(source position) to stdout</dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
