---
title: "rrdlist(1)"
name: "rrdlist"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrdlist/"
description: "rrdlist – List directories and rrd databases."
---

<p>rrdlist – List directories and rrd databases.</p> <h2>SYNOPSIS</h2>
<pre><code>rrdtool list [--daemon|-d address] [--noflush|-F] [--recursive|-r] path</code></pre><h2>DESCRIPTION</h2>
<p>The <b>list</b> function provides an 'ls-like' interface for traversing and listing the rrd database tree.</p>
<p>When using the <b>--daemon</b> option, the <b>list</b> function connects to rrdcached, the RRD caching daemon, and issues a &quot;list&quot; command for the given path.</p>
<dl> 
<dt><i>path</i></dt> 
<dd>The path (starting with '/') with '/' being the rrdcached base_dir.</dd> 
<dt><b>--daemon</b>|<b>-d</b> <i>address</i></dt> 
<dd>Address of the rrdcached daemon. If not specified, the RRDCACHED_ADDRESS environment variable must be set (see below). For a list of accepted formats, see the <b>-l</b> option in the rrdcached manual.  <pre> rrdtool list --daemon 127.0.0.1:42218 /cluster/nodes/node1
    </pre> </dd> 
<dt><b>--noflush</b>|<b>-F</b></dt> 
<dd>When using a daemon, &quot;rrdtool list&quot; will usually flush its cache to the disk before performing operations. This option disables cache flushing.</dd> 
<dt><b>--recursive</b>|<b>-r</b></dt> 
<dd>Make the list of rrd databases recursive.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables may be used to change the behavior of &quot;rrdtool list&quot;:</p>
<dl> 
<dt><b>RRDCACHED_ADDRESS</b></dt> 
<dd>If this environment variable is set it will have the same effect as specifying the &quot;--daemon&quot; option on the command line. If both are present, the command line argument takes precedence.</dd>
</dl> <h2>AUTHOR</h2>
<p>Sebastien Dugue &lt;sebastien.dugue@atos.net&gt;</p>
