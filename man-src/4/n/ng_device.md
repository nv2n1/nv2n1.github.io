---
title: "ng_device(4)"
name: "ng_device"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_device/"
description: "ng_device – device netgraph node type"
---

<p><code>ng_device</code> – device netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_device.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>A <code>device</code> node is both a netgraph node and a system device interface. When a <code>device</code> node is created, a new device entry appears which is accessible via the regular file operators such as <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-close/">close</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), etc.</p>
<p>The first node is created as /dev/ngd0, all subsequent nodes /dev/ngd1, /dev/ngd2, etc.</p> <h2>HOOKS</h2>
<p>A <code>device</code> node has a single hook with an arbitrary name. All data coming in over the hook will be presented to the device for <a href="/docs/linux/man/2-read/">read</a>(2). All data coming in from the device entry by <a href="/docs/linux/man/2-write/">write</a>(2) will be forwarded to the hook.</p> <h2>CONTROL MESSAGES</h2>
<p>The <code>device</code> node supports one non-generic control message:</p>
<dl> 
<dt><code>NGM_DEVICE_GET_DEVNAME</code></dt> 
<dd>Returns device name corresponding to a node.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or upon hook disconnection. The associated device entry is removed and becomes available for use by future <code>device</code> nodes.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>device</code> node type was first implemented in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Mark Santcroos &lt;<a href="mailto:marks@ripe.net">marks@ripe.net</a>&gt; <br/> Gleb Smirnoff &lt;<a href="mailto:glebius@FreeBSD.org">glebius@FreeBSD.org</a>&gt;</p>
