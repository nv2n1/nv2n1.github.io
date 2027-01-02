---
title: "axis-remote(1)"
name: "axis-remote"
section: "1"
letter: "a"
url: "/docs/linux/man/1-axis-remote/"
description: "axis-remote – AXIS Remote Interface"
---

<p>axis-remote – AXIS Remote Interface</p> <h2>SYNOPSIS</h2>
<pre><code>axis-remote OPTIONS|FILENAME</code></pre><h2>DESCRIPTION</h2>
<p><b>axis-remote</b> is a small script that triggers commands in a running AXIS GUI.</p>
<dl> 
<dt>Use <b>axis-remote --help</b> for further information.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ping</b>, <b>-p</b></dt> 
<dd>Check whether AXIS is running.</dd> 
<dt><b>--reload</b>, <b>-r</b></dt> 
<dd>Make AXIS reload the currently loaded file.</dd> 
<dt><b>--clear</b>, <b>-c</b></dt> 
<dd>Make AXIS clear the backplot.</dd> 
<dt><b>--quit</b>, <b>-q</b></dt> 
<dd>Make AXIS quit.</dd> 
<dt><b>--help</b>, <b>-h</b>, <b>-?</b></dt> 
<dd>Display a list of valid parameters for <b>axis-remote</b>.</dd> 
<dt><b>--mdi COMMAND</b>, <b>-m COMMAND</b></dt> 
<dd>Run the MDI command <b>COMMAND</b>.</dd> 
<dt><b>FILENAME</b></dt> 
<dd>Load the G-code file <b>FILENAME</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>axis(1)</b></p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at /usr/share/doc/linuxcnc/.</p>
 <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>This man page written by Alex Joni, as part of the LinuxCNC project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Alex Joni. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
