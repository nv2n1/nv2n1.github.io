---
title: "fw_setenv(8)"
name: "fw_setenv"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fw_setenv/"
description: "fw_setenv – Tool for modifying the environment for the bootloader U-Boot"
---

<p>fw_setenv – Tool for modifying the environment for the bootloader U-Boot</p> <h2>SYNOPSIS</h2>
<pre><code>fw_setenv name [ value ]</code></pre><h2>DESCRIPTION</h2>
<p>fw_setenv is a simple tool for modifying the environment for the bootloader U-Boot. The variable <i>name</i> is updated to hold <i>value</i> if it is already set in the environment, else it is created and set. If only the <i>name</i> argument is given, the corresponding variable is deleted. This version of fw_printenv stems from libubootenv and does not hold a built-in default environment. Instead, the default environment is read from a file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>print a help message</dd> 
<dt><b>-c, --config &lt;filename&gt;</b></dt> 
<dd>configuration file (old fw_env.config)</dd> 
<dt><b>-f, --defenv &lt;filename&gt;</b></dt> 
<dd>default environment if no one found</dd> 
<dt><b>-V</b></dt> 
<dd>print program's version</dd> 
<dt><b>-s, --script &lt;filename&gt;</b></dt> 
<dd>read variables to be set from a script</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/fw_env.config</b></dt> 
<dd>Configuration file for fw_setenv. Default value of the --config option.</dd> 
<dt><b>/etc/u-boot-initial-env</b></dt> 
<dd>Default U-Boot environment. Default value of the --defenv option.</dd>
</dl> <h2>SEE ALSO</h2>
<p>fw_printenv(8)</p>
