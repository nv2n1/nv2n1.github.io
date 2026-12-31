---

title: "log4c-config(1)"
name: "log4c-config"
section: "1"
letter: "l"
url: "/docs/linux/man/1-log4c-config/"
description: "log4c-config – script to get information about the installed version of log4c"
---

<p>log4c-config – script to get information about the installed version of log4c</p> <h2>SYNOPSIS</h2>
<pre><code>log4c-config [--prefix] [--libs] [--cflags] [--version] [--help]</code></pre><h2>DESCRIPTION</h2>
<p><i>log4c-config</i> is a tool that is used to determine the compile and linker flags that should be used to compile and link programs that use <i>log4c</i>.</p> <h2>OPTIONS</h2>
<p><i>log4c-config</i> accepts the following options:</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of <i>log4c</i> on the standard output.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>log4c</i> program.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a <i>log4c</i> program.</dd> 
<dt><b>--prefix</b></dt> 
<dd>Print the prefix with which log4c was compiled.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was copied from xml2-config manpage written by Fredrik Hallenberg &lt;hallon@lysator.liu.se&gt;. It was modified by František Dvořák &lt;valtri@civ.zcu.cz&gt;.</p>
