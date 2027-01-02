---
title: "pyvcp(1)"
name: "pyvcp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyvcp/"
description: "pyvcp – Virtual Control Panel for LinuxCNC"
---

<p>pyvcp – Virtual Control Panel for LinuxCNC</p> <h2>SYNOPSIS</h2>
<pre><code>pyvcp [-g WxH+X+Y] [-c component-name] myfile.xml</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b> <i>WxH+X+Y</i></dt> 
<dd>This sets the initial geometry of the root window. Use 'WxH' for just size, '+X+Y' for just position, or 'WxH+X+Y' for both. Size / position use pixel units. Position is referenced from top left.</dd> 
<dt><b>-c</b> <i>component-name</i></dt> 
<dd>Use <i>component-name</i> as the HAL component name. If the component name is not specified, the basename of the XML file is used.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>Python Virtual Control Panel</i> in the LinuxCNC documentation for a description of the xml syntax, along with examples.</p>
