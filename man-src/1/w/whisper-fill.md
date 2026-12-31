---

title: "whisper-fill(1)"
name: "whisper-fill"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whisper-fill/"
description: "whisper-fill – merge two whisper database files"
---

<p>whisper-fill – merge two whisper database files</p> <h2>SYNOPSIS</h2>
<pre><code>whisper-fill src dst</code></pre><h2>DESCRIPTION</h2>
<p>This command merges two whisper database files. Acts like whisper-merge, but don't overwrite data that is already present in the target file. whisper-fill adds only the missing data.</p>
<p>The options are described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show the embedded help.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>whisper</b> is a fixed size database, created by Chris Davis.</p>
<p>This manual page was written by Jonas Genannt &lt;jonas.genannt@capi2name.de&gt;, for the Debian project (but may be used by others).</p>
