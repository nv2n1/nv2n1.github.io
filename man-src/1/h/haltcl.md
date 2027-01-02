---
title: "haltcl(1)"
name: "haltcl"
section: "1"
letter: "h"
url: "/docs/linux/man/1-haltcl/"
description: "haltcl – manipulate the LinuxCNC HAL from the command line using a Tcl interpreter."
---

<p>haltcl – manipulate the LinuxCNC HAL from the command line using a Tcl interpreter.</p>
 <h2>SYNOPSIS</h2>
<pre><code>haltcl [-i &lt;INI file&gt;] [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>haltcl</b> is used to manipulate the HAL (Hardware Abstraction Layer) from the command line using a Tcl interpreter. <b>haltcl</b> can optionally read commands from a file (filename), allowing complex HAL configurations to be set up with a single command.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b> <i>&lt;INI file&gt;</i></dt> 
<dd>If specified, the INI file is read and used to create Tcl global variable arrays. An array is created for each SECTION of the INI file with elements for each ITEM in the section.</dd>
</dl>
<p> <br/> For example, if the INI file contains: <br/> [SECTION_A]ITEM_1 = 1 <br/> [SECTION_A]ITEM_2 = 2 <br/> [SECTION_B]ITEM_1 = 10</p>
<p> <br/> The corresponding Tcl variables are: <br/> SECTION_A(ITEM_1) = 1 <br/> SECTION_A(ITEM_2) = 2 <br/> SECTION_B(ITEM_1) = 10</p>
<dl> 
<dt><b>-ini</b> <i>&lt;INI file&gt;</i> -- declining usage, use <b>-i</b> <i>&lt;INI file&gt;</i></dt> 
 
<dt><b>filename</b></dt> 
<dd>If specified, the Tcl commands of <b>filename</b> are executed. If no filename is specified, haltcl opens an interactive session.  </dd>
</dl> <h2>COMMANDS</h2>
<p><b>haltcl</b> includes the commands of a Tcl interpreter augmented with commands for the hal language as described for <b>halcmd</b>(1). The augmented commands can be listed with the command:</p>
<p> <br/> haltcl: hal --commands</p>
<p> <br/> addf alias delf delsig getp gets ptype stype help linkpp linkps linksp list loadrt loadusr lock net newsig save setexact_for_test_suite_only setp sets show source start status stop unalias unlinkp unload unloadrt unloadusr unlock waitusr</p>
<p>Two of the augmented commands, 'list' and 'gets', require special treatment to avoid conflict with Tcl built-in commands having the same names. To use these commands, precede them with the keyword 'hal':</p>
<p> <br/> hal list <br/> hal gets</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to the LinuxCNC bug tracker ⟨URL: https://github.com/LinuxCNC/linuxcnc/issues ⟩.</p> <h2>COPYRIGHT</h2>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><b>halcmd</b>(1), <b>halrun</b>(1)</p>
