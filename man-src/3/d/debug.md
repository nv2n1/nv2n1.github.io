---
title: "Debug(3)"
name: "debug"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debug/"
description: "vpSetDebug – enable/disable debugging options"
---

<p>vpSetDebug – enable/disable debugging options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpSetDebug(vpc, flag, value)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>flag;</i></dd> 
 
<dd>int <i>value;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>flag</i></dt> 
<dd>Constant that specifies the debugging option to be adjusted.</dd> 
<dt><i>value</i></dt> 
<dd>New value for the option (boolean: 0 or 1).</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpSetDebug</b> is used to enable or disable a debugging option in a rendering context. The debugging options cause messages to be printed during execution. These messages are probably useless without a good understanding of the source code. If the <i>value</i> option is 0 then the option is disabled; otherwise it is enabled. The following list summarizes all available options:</p>
<dl> 
<dt>VPDEBUG_VIEW</dt> 
<dd>view transform calculations</dd> 
<dt>VPDEBUG_RENDER</dt> 
<dd>high-level rendering stages</dd> 
<dt>VPDEBUG_RBUF</dt> 
<dd>intermediate image (render buffer) allocation</dd> 
<dt>VPDEBUG_OPCCORRECT</dt> 
<dd>opacity correction</dd> 
<dt>VPDEBUG_DEPTHCUE</dt> 
<dd>depth cueing</dd> 
<dt>VPDEBUG_PYRAMID</dt> 
<dd>pyramid construction</dd> 
<dt>VPDEBUG_OCTREE</dt> 
<dd>octree construction</dd> 
<dt>VPDEBUG_CLSFYOCTREE</dt> 
<dd>octree classification</dd> 
<dt>VPDEBUG_OCTREERUNS</dt> 
<dd>runs computed from octree</dd> 
<dt>VPDEBUG_OCTREETRAVERSE</dt> 
<dd>octree traversal</dd> 
<dt>VPDEBUG_TRANSPOSE</dt> 
<dd>volume transposing</dd> 
<dt>VPDEBUG_COMPOSITE</dt> 
<dd>compositing</dd>
</dl>
<p>The VolPack library must be compiled with the -DDEBUG compiler option for this function to have any effect.</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return value is possible:</p>
<dl> 
<dt>VPERROR_BAD_OPTION</dt> 
<dd>The <i>flag</i> argument is invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3)</p>
