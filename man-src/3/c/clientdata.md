---
title: "ClientData(3)"
name: "clientdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clientdata/"
description: "vpSetClientData – define a client data pointer"
---

<p>vpSetClientData – define a client data pointer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpSetClientData(vpc, client_data)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>void *<i>client_data;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>client_data</i></dt> 
<dd>Pointer to application-specific client data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpSetClientData</b> is used to store a pointer to application-specific client data in the VolPack context. This pointer is passed to some of the callback routines (see <a href="/docs/linux/man/3-vpsetcallback/">vpSetCallback</a>(3)) to allow the application to define its own state variables. The pointer is not used by VolPack.</p> <h2>ERRORS</h2>
<p>The return value is always VP_OK.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vpsetcallback/">vpSetCallback</a>(3)</p>
