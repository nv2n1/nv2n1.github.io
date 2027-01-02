---
title: "adnsheloex(1)"
name: "adnsheloex"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adnsheloex/"
description: "adnsheloex – Asynchronous-capable DNS client utilities"
---

<p>adnsheloex – Asynchronous-capable DNS client utilities</p> <h2>DESCRIPTION</h2>
<p>usage: adnsheloex [&lt;options&gt;] [&lt;logfile&gt;]</p>
<dl> 
 
<dd>adnsheloex <b>--version</b>|--help</dd>
</dl>
<p>options: <b>-c</b> &lt;concurrency&gt; set max number of outstanding queries</p>
<dl> 
<dt><b>-p</b></dt> 
<dd>use <a href="/docs/linux/man/2-poll/">poll</a>(2) instead of <a href="/docs/linux/man/2-select/">select</a>(2)</dd> 
<dt><b>-d</b></dt> 
<dd>turn on debugging</dd> 
<dt><b>-C</b> &lt;config&gt;</dt> 
<dd>use instead of contents of resolv.conf</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright Ian Jackson and contributors <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
