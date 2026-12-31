---

title: "whisper-resize(1)"
name: "whisper-resize"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whisper-resize/"
description: "whisper-resize – resize a whisper database"
---

<p>whisper-resize – resize a whisper database</p> <h2>SYNOPSIS</h2>
<pre><code>whisper-resize path secondsPerPoint:pointsToStore [secondsPerPoint:pointsToStore]*</code></pre><h2>DESCRIPTION</h2>
<p>This command resizes a whisper fixed-size database.</p>
<p>The options are described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--force</b></dt> 
<dd>Force a destructive change to an existing database.</dd> 
<dt><b>--newfile</b></dt> 
<dd>Create a new database file without removing the existing one.</dd> 
<dt><b>--xFilesFactor</b></dt> 
<dd>The fraction of data points in a propagation interval that must have known values for a propagation to occur.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show the embedded help.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>whisper</b> is a fixed size database, created by Chris Davis.</p>
<p>This manual page was written by Elliot Murphy &lt;elliot@ubuntu.com&gt;, for the Debian project (but may be used by others).</p>
