---
title: "jupyter-kernel(1)"
name: "jupyter-kernel"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jupyter-kernel/"
description: "jupyter-kernel – Run a kernel locally in a subprocess"
---

<p>jupyter-kernel – Run a kernel locally in a subprocess</p> <h2>SYNOPSIS</h2>
<pre><code>jupyter kernel &lt;options&gt;</code></pre><h2>DESCRIPTION</h2>
<p>jupyter-kernel provides a wrapper to invoke computational kernels known to jupyter.</p> <h2>OPTIONS</h2>
<p><b>--debug</b></p>
<dl> 
 
<dd>Set log level to logging.DEBUG (maximize logging output)</dd>
</dl>
<p><b>--kernel=</b>KERNEL</p>
<dl> 
 
<dd>Name of kernel to launch (default: python3)</dd>
</dl>
<p><b>--ip=</b>IP</p>
<dl> 
 
<dd>IP to listen on. Setting this to other than the default (localhost) will allow clients on other hosts to connect.</dd>
</dl>
