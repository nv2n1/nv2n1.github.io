---

title: "rrdlast(1)"
name: "rrdlast"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrdlast/"
description: "rrdlast – Return the date of the last data sample in an RRD"
---

<p>rrdlast – Return the date of the last data sample in an RRD</p> <h2>SYNOPSIS</h2>
<pre><code>rrdtool last filename [--daemon|-d address]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>last</b> function returns the UNIX timestamp of the most recent update of the RRD.</p>
<dl> 
<dt><i>filename</i></dt> 
<dd>The name of the <b>RRD</b> that contains the data.</dd> 
<dt><b>--daemon</b>|<b>-d</b> <i>address</i></dt> 
<dd>Address of the rrdcached daemon. If specified, a &quot;flush&quot; command is sent to the server before reading the RRD files. This allows <b>rrdtool</b> to return fresh data even if the daemon is configured to cache values for a long time. For a list of accepted formats, see the <b>-l</b> option in the rrdcached manual.  <pre> rrdtool last --daemon unix:/var/run/rrdcached.sock /var/lib/rrd/foo.rrd
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables may be used to change the behavior of &quot;rrdtool last&quot;:</p>
<dl> 
<dt><b>RRDCACHED_ADDRESS</b></dt> 
<dd>If this environment variable is set it will have the same effect as specifying the &quot;--daemon&quot; option on the command line. If both are present, the command line argument takes precedence.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Wright &lt;rwwright@home.com&gt; Daemon support added by Steve Shipway &lt;steve@steveshipway.org&gt;</p>
