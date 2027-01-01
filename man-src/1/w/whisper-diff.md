---
title: "whisper-diff(1)"
name: "whisper-diff"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whisper-diff/"
description: "whisper-diff – Check the differences between whisper files"
---

<p>whisper-diff – Check the differences between whisper files</p> <h2>SYNOPSIS</h2>
<pre><code>whisper-diff [options] path_a path_b</code></pre><h2>DESCRIPTION</h2>
<p>This command checks the differences between whisper files. This can be used as a sanity check before merging.</p>
<p>The options are described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--summary</b></dt> 
<dd>Show a summary of differences.</dd> 
<dt><b>--ignore-empty</b></dt> 
<dd>Skip comparison if either value is undefined.</dd> 
<dt><b>--columns</b></dt> 
<dd>Print output in simple columns.</dd> 
<dt><b>--no-headers</b></dt> 
<dd>Do not print column headers.</dd> 
<dt><b>--until=UNTIL</b></dt> 
<dd>Unix epoch time of the end of diffing request interval (default: now)</dd> 
<dt><b>--json</b></dt> 
<dd>Output results in JSON format.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show the embedded help.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>whisper</b> is a fixed size database, created by Chris Davis.</p>
<p>This manual page was written by Alexandre Rossi &lt;niol@zincube.net&gt;, for the Debian project (but may be used by others).</p>
