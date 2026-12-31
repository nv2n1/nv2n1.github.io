---

title: "rrdflushcached(1)"
name: "rrdflushcached"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrdflushcached/"
description: "rrdflushcached – Flush the values for a specific RRD file from memory."
---

<p>rrdflushcached – Flush the values for a specific RRD file from memory.</p> <h2>SYNOPSIS</h2>
<pre><code>rrdtool flushcached [--daemon|-d address] filename [filename ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>flushcached</b> function connects to rrdcached, the RRD caching daemon, and issues a &quot;flush&quot; command for the given files. The daemon will put the files to the head of the update queue so they are written &quot;soon&quot;. The status will be returned only after the files' pending updates have been written to disk.</p>
<dl> 
<dt><i>filename</i></dt> 
<dd>The name(s) of the <b>RRD</b> file(s) that are to be written to disk.</dd> 
<dt><b>--daemon</b>|<b>-d</b> <i>address</i></dt> 
<dd>Address of the rrdcached daemon. If not specified, the RRDCACHED_ADDRESS environment variable must be set (see below). For a list of accepted formats, see the <b>-l</b> option in the rrdcached manual.  <pre> rrdtool flushcached --daemon unix:/var/run/rrdcached.sock /var/lib/rrd/foo.rrd
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables may be used to change the behavior of &quot;rrdtool flushcached&quot;:</p>
<dl> 
<dt><b>RRDCACHED_ADDRESS</b></dt> 
<dd>If this environment variable is set it will have the same effect as specifying the &quot;--daemon&quot; option on the command line. If both are present, the command line argument takes precedence.</dd>
</dl> <h2>AUTHOR</h2>
<p>Florian Forster &lt;octo at verplant.org&gt;</p>
