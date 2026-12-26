---
title: "runc-events(8)"
name: "runc-events"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-events/"
description: "runc-events – display container events and statistics."
---

<p><b>runc-events</b> - display container events and statistics.</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc events [option ...] container-id</code></pre><h2>DESCRIPTION</h2>
<p>The <b>events</b> command displays information about the container. By default, it works continuously, displaying stats every 5 seconds, and container events as they occur.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--interval</b> <i>time</i></dt> 
<dd>Set the stats collection interval. Default is <b>5s</b>.  </dd> 
<dt><b>--stats</b></dt> 
<dd>Show the container's stats once then exit.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>
