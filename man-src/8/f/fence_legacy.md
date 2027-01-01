---
title: "fence_legacy(8)"
name: "fence_legacy"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_legacy/"
description: "fence_legacy – Part of the Pacemaker cluster resource manager"
---

<p>fence_legacy – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>fence_legacy [options]</code></pre><h2>DESCRIPTION</h2>
<p>Helper that presents a Pacemaker-style interface for Linux-HA stonith plugins</p>
<p>Should never be invoked by the user directly</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>usage</dd> 
<dt><b>-t</b> &lt;sub agent&gt;</dt> 
<dd>sub agent</dd> 
<dt><b>-n</b> &lt;name&gt;</dt> 
<dd>nodename</dd> 
<dt><b>-o</b> &lt;string&gt;</dt> 
<dd>Action: on | off | reset (default) | stat | hostlist</dd> 
<dt><b>-s</b> &lt;stonith&gt;</dt> 
<dd>stonith command</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode</dd> 
<dt><b>-V</b></dt> 
<dd>version</dd>
</dl>
