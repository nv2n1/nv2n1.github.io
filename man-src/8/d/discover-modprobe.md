---
title: "discover-modprobe(8)"
name: "discover-modprobe"
section: "8"
letter: "d"
url: "/docs/linux/man/8-discover-modprobe/"
description: "discover-modprobe – kernel module loading using discover(1)"
---

<p>discover-modprobe – kernel module loading using discover(1)</p> <h2>SYNOPSIS</h2>
<pre><code>discover-modprobe [-n] [-v]</code></pre><h2>Description</h2>
<p><b>discover-modprobe</b> loads kernel modules identified by <b>discover</b>. It will typically be invoked automatically at boot time.</p> <h2>Options</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>Echo the <b>modprobe</b> invocations instead of running them.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd>
</dl> <h2>Files</h2>
<dl> 
<dt><b>/etc/discover-modprobe.conf</b></dt> 
<dd>This configuration file defines the types of modules to load by default, and specific modules <i>not</i> to load.</dd> 
<dt><b>/var/lib/discover/crash</b></dt> 
<dd>A crash file written and erased each time <b>discover-modprobe</b> attempts to load a module. If the file lingers, the computer is assumed to have crashed while loading that module, and the module name is added to <b>discover-modprobe.conf</b> as a module to skip in the future.  </dd>
</dl> <h2>See Also</h2>
<p>discover-modprobe.conf(5), <a href="/docs/linux/man/8-modprobe/">modprobe</a>(8), discover(1)</p>
