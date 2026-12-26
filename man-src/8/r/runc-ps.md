---
title: "runc-ps(8)"
name: "runc-ps"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-ps/"
description: "runc-ps – display the processes inside a container"
---

<p><b>runc-ps</b> - display the processes inside a container</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc ps [option ...] container-id [ps-option ...]</code></pre><h2>DESCRIPTION</h2>
<p>The command <b>ps</b> is a wrapper around the stock <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) utility, which filters its output to only contain processes belonging to a specified <i>container-id</i>. Therefore, the PIDs shown are the host PIDs.</p>

<p>Any <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) options can be used, but some might break the filtering. In particular, if PID column is not available, an error is returned, and if there are columns with values containing spaces before the PID column, the result is undefined.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--format</b>|<b>-f</b> <b>table</b>|<b>json</b></dt> 
<dd>Output format. Default is <b>table</b>. The <b>json</b> format shows a mere array of PIDs belonging to a container; if used, all <b>ps</b> options are gnored.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-runc-list/">runc-list</a></b>(8), <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>
