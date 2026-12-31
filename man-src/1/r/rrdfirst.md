---

title: "rrdfirst(1)"
name: "rrdfirst"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrdfirst/"
description: "rrdfirst – Return the date of the first data sample in an RRA within an RRD"
---

<p>rrdfirst – Return the date of the first data sample in an RRA within an RRD</p> <h2>SYNOPSIS</h2>
<pre><code>rrdtool first filename [--rraindex number] [--daemon|-d address]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>first</b> function returns the UNIX timestamp of the first data sample entered into the specified RRA of the RRD file.</p>
<dl> 
<dt><i>filename</i></dt> 
<dd>The name of the <b>RRD</b> that contains the data.</dd> 
<dt><b>--rraindex</b> <i>number</i></dt> 
<dd>The index number of the <b>RRA</b> that is to be examined. If not specified, the index defaults to zero. <b>RRA</b> index numbers can be determined through <b>rrdtool info</b>.</dd> 
<dt><b>--daemon</b>|<b>-d</b> <i>address</i></dt> 
<dd>Address of the rrdcached daemon. For a list of accepted formats, see the <b>-l</b> option in the rrdcached manual.  <pre> rrdtool first --daemon unix:/var/run/rrdcached.sock /var/lib/rrd/foo.rrd
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Burton Strauss &lt;Burton@ntopSupport.com&gt; Daemon support added by Steve Shipway &lt;steve@steveshipway.org&gt;</p>
