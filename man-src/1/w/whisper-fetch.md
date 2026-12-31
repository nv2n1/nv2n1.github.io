---

title: "whisper-fetch(1)"
name: "whisper-fetch"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whisper-fetch/"
description: "whisper-fetch – extract records from a whisper database"
---

<p>whisper-fetch – extract records from a whisper database</p> <h2>SYNOPSIS</h2>
<pre><code>whisper-fetch [options] path</code></pre><h2>DESCRIPTION</h2>
<p>This command retrieves records from a whisper fixed-size database.</p>
<p>The options are described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--from</b></dt> 
<dd>Unix epoch time of the beginning of your requested interval (default: 24 hours ago).</dd> 
<dt><b>--until</b></dt> 
<dd>Unix epoch time of the end of your requested interval (default: now).</dd> 
<dt><b>--json</b></dt> 
<dd>Output results in JSON form.</dd> 
<dt><b>--pretty</b></dt> 
<dd>Show human-readable timestamps instead of unix times.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show the embedded help.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>whisper</b> is a fixed size database, created by Chris Davis.</p>
<p>This manual page was written by Elliot Murphy &lt;elliot@ubuntu.com&gt;, for the Debian project (but may be used by others).</p>
