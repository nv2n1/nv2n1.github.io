---
title: "halrun(1)"
name: "halrun"
section: "1"
letter: "h"
url: "/docs/linux/man/1-halrun/"
description: "halrun – manipulate the LinuxCNC HAL from the command line"
---

<p>halrun – manipulate the LinuxCNC HAL from the command line</p> <h2>SYNOPSIS</h2>
<p>halrun -h</p><p>halrun [-I] [halcmd_opts] [filename[.hal|.tcl]]</p><p>halrun -T [halcmd_opts] [filename[.hal|.tcl]]</p><p>halrun -U</p><h2>DESCRIPTION</h2>
<p><b>halrun</b> is a convenience script used to manipulate the HAL (Hardware Abstraction Layer) from the command line. When invoked, <b>halrun</b>:</p>
<p> <br/> Sets up the realtime environment. <br/> Executes a command interpreter (<b>halcmd</b> or <b>haltcl</b>). <br/> (Optionally) runs an interactive session. <br/> Tears down the realtime environment.</p>
<p> <br/> If no filename is specified, an interactive session is started. <br/> The session will use <b>halcmd</b>(1) unless -T is specified in <br/> which case <b>haltcl</b>(1) will be used.</p>
<p> <br/> If a filename is specified and neither the -I nor the -T option <br/> is included, the filename will be processed by the command <br/> interpreter corresponding to the filename extension (<b>halcmd</b> <br/> or <b>haltcl</b>). After processing, the realtime environment <br/> will be torn down.</p>
<p> <br/> If a filename is specified and the -I or -T option is included, <br/> the file is processed by the appropriate command interpreter and <br/> then an interactive session is started for <b>halcmd</b> or <br/> <b>haltcl</b> according to the -I or -T option.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>halcmd_opts</b></dt> 
<dd>When a .hal file is specified, the <b>halcmd_opts</b> are passed to <b>halcmd</b>. See the man page for <b>halcmd</b>(1). When a .tcl file is specified, the only valid options are: <br/> -i &lt;INI file&gt; <br/> -f &lt;filename[.tcl|.hal]&gt; (alternate means of specifying a file)</dd> 
<dt><b>-I</b></dt> 
<dd>Run an interactive <b>halcmd</b> session</dd> 
<dt><b>-T</b></dt> 
<dd>Run an interactive <b>haltcl</b> session.</dd> 
<dt><b>-U</b></dt> 
<dd>Forcibly cause the realtime environment to exit. It releases the HAL mutex, requests that all HAL components unload, and stops the realtime system. <b>-U</b> must be the only commandline argument.</dd> 
<dt><b>-h</b></dt> 
<dd>display a brief help screen and exit</dd>
</dl> <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>Original version by John Kasunich, as part of the LinuxCNC Enhanced Machine Controller project. Now includes major contributions by several members of the project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the LinuxCNC bug tracker ⟨URL: https://github.com/LinuxCNC/linuxcnc/issues ⟩.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 John Kasunich. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><b>halcmd</b>(1), <b>haltcl</b>(1)</p>
