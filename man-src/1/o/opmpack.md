---
title: "opmpack(1)"
name: "opmpack"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opmpack/"
description: "opmpack – Validator and printer of deck in Eclipse files without comments"
---

<p>opmpack – Validator and printer of deck in Eclipse files without comments</p> <h2>SYNOPSIS</h2>
<pre><code>opmpack [OPTIONS] ECL_DECK_FILENAME</code></pre><h2>DESCRIPTION</h2>
<p>The opmpack program will load a deck, resolve all include files and then print it out again on stdout. All comments will be stripped and the value types will be validated.</p> <h2>OPTIONS</h2>
<p>By passing the option <b>-o</b> you can redirect the output to a file or a directory.</p>
<p>Print on stdout:</p>
<dl> 
<dt>opmpack</dt> 
<dd><i>/path/to/case/CASE.DATA</i></dd>
</dl>
<p>Print MY_CASE.DATA in /tmp:</p>
<dl> 
 
<dd>opmpack <b>-o</b> <i>/tmp</i> /path/to/MY_CASE.DATA</dd>
</dl>
<p>Print NEW_CASE in cwd:</p>
<dl> 
 
<dd>opmpack <b>-o</b> NEW_CASE.DATA path/to/MY_CASE.DATA</dd>
</dl>
<p>As an alternative to the <b>-o</b> option you can use <b>-c</b>; that is equivalent to <b>-o</b> - but restart and import files referred to in the deck are also copied. The <b>-o</b> and <b>-c</b> options are mutually exclusive.</p>
