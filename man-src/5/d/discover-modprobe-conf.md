---
title: "discover-modprobe.conf(5)"
name: "discover-modprobe-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-discover-modprobe-conf/"
description: "discover-modprobe.conf – configuration file for discover-modprobe(5)"
---

<p>discover-modprobe.conf – configuration file for discover-modprobe(5)</p> <h2>Description</h2>
<p><b>discover-modprobe.conf</b> is the configuration file for <b>discover-modprobe</b>, which is responsible for retrieving and loading kernel modules.</p>

<p><b>Warning:</b></p><p>This file is a shell script, and as such is subject to a string variable assignment syntax. No space is allowed between the variable name, the equal (=) sign, and the value(s) assigned. If multiple values are to be assigned, the list must be space-delimited with surrounding quotes.</p> <p>Two directives can be used in this file: <b>types</b> and <b>skip</b>. Both can be defined multiple times.</p>
<dl> 
<dt><b>types</b></dt> 
<dd>This describes the classes of hardware that should be scanned and queried.</dd> 
<dt><b>skip</b></dt> 
<dd>These modules should never be loaded. See the ``<i>Files</i>'' section for details on the mechanism for generating these entries automatically.</dd>
</dl> <h2>Files</h2>
<dl> 
<dt><b>/var/lib/discover/crash</b></dt> 
<dd>A crash file written and erased each time <b>discover-modprobe</b> attempts to load a module. If the file lingers, the computer is assumed to have crashed while loading that module, and the module name is added to <b>discover-modprobe.conf</b> as a module to skip in the future.  </dd>
</dl> <h2>See Also</h2>
<p>discover-modprobe(8), <a href="/docs/linux/man/8-modprobe/">modprobe</a>(8), discover(1)</p>
