---
title: "dtop(8)"
name: "dtop"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dtop/"
description: "dtop – display diod performance"
---

<p>dtop – display diod performance</p> <h2>SYNOPSIS</h2>
<pre><code>dtop [-h hostlist] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>dtop</b> connects to <b>diod</b> servers and displays performance information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --hostlist HOSTS</i></dt> 
<dd>Specify the lists of <b>diod</b> servers that <b>dtop</b> monitors. Multiple hosts may be separated by commas, and host ranges may be included in the list, e.g. <i>x[1-3,42]</i> is equivalent to <i>x1,x2,x3,x42</i>. By default, <b>dtop</b> monitors <i>localhost</i>. Note that <b>dtop</b> uses the &quot;ctl&quot; synthetic file system. &quot;ctl&quot; must be explicitly exported.</dd> 
<dt><i>-P, --poll-period SEC</i></dt> 
<dd>Set the polling period. SEC may be a floating point number. The default is 1 second.</dd> 
<dt><i>-p, --port PORT</i></dt> 
<dd>Specify the server port number for all monitored servers (default 564).</dd>
</dl> <h2>SEE ALSO</h2>
<p>diod (8)</p>
