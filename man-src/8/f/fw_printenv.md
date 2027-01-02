---
title: "fw_printenv(8)"
name: "fw_printenv"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fw_printenv/"
description: "fw_printenv – Tool for printing the environment for the bootloader U-Boot"
---

<p>fw_printenv – Tool for printing the environment for the bootloader U-Boot</p> <h2>SYNOPSIS</h2>
<pre><code>fw_printenv [ name ... ]</code></pre><h2>DESCRIPTION</h2>
<p>fw_printenv is a simple tool for printing the environment for the bootloader U-Boot. All environment variables matching the names given as arguments are shown. If fw_printenv is called without any arguments the entire environment is printed. This version of fw_printenv stems from libubootenv and does not hold a built-in default environment. Instead, the default environment is read from a file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>print a help message</dd> 
<dt><b>-c, --config &lt;filename&gt;</b></dt> 
<dd>configuration file (old fw_env.config)</dd> 
<dt><b>-f, --defenv &lt;filename&gt;</b></dt> 
<dd>default environment if no one found</dd> 
<dt><b>-V</b></dt> 
<dd>print program's version</dd> 
<dt><b>-n, --no-header</b></dt> 
<dd>do not print variable name</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/fw_env.config</b></dt> 
<dd>Configuration file for fw_printenv. Default value of the --config option.</dd> 
<dt><b>/etc/u-boot-initial-env</b></dt> 
<dd>Default U-Boot environment. Default value of the --defenv option.</dd>
</dl> <h2>SEE ALSO</h2>
<p>fw_setenv(8)</p>
