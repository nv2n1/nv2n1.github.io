---

title: "rrd2whisper(1)"
name: "rrd2whisper"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrd2whisper/"
description: "rrd2whisper – convert an RRD database to a whisper database"
---

<p>rrd2whisper – convert an RRD database to a whisper database</p> <h2>SYNOPSIS</h2>
<pre><code>wrrd2whisper rrd_path</code></pre><h2>DESCRIPTION</h2>
<p>This command converts an RRD database to a whisper fixed-size database.</p>
<p>The options are described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--xFilesFactor</b></dt> 
<dd>The fraction of data points in a propagation interval that must have known values for a propagation to occur.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show the embedded help.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>whisper</b> is a fixed size database, created by Chris Davis.</p>
<p>This manual page was written by Elliot Murphy &lt;elliot@ubuntu.com&gt;, for the Debian project (but may be used by others).</p>
