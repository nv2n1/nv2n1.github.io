---
title: "emccalib(1)"
name: "emccalib"
section: "1"
letter: "e"
url: "/docs/linux/man/1-emccalib/"
description: "emccalib – Adjust ini tuning variables on the fly with save option"
---

<p>emccalib – Adjust ini tuning variables on the fly with save option</p> <h2>SYNOPSIS</h2>
<pre><code>emccalib.tcl [options]</code></pre><h2>DESCRIPTION</h2>
<p>The Calibration assistant. This tool Reads the HAL file and for every <i>setp</i> that uses a variable from the INI file that is in an [AXIS_L], [JOINT_N], [SPINDLE_S], or [TUNE] section it creates an entry that can be edited and tested.</p> <h2>USAGE</h2>
<p>The calibration/tuning tool supports the following stanzas:</p>
 <pre>[JOINT_N], [AXIS_L], [SPINDLE_S], [TUNE]</pre> <p>where <i>N</i> is a joint number (0 .. ([KINS]JOINTS-1) ), <i>L</i> is an axis coordinate letter (X,Y,Z,A,B,C,U,V,W), and <i>S</i> is a spindle number (0 .. 9).</p>

<p><br/>
<b>Note</b></p><p>The number of allowed spindles is 8 but legacy configurations may include a stanza [SPINDLE_9] unrelated to an actual spindle number.</p>
 
<p><br/>
<b>Note</b></p><p>The [TUNE] stanza may be used for specifying tunable items not relevant to the other supported stanzas.</p>
 <h2>EXIT STATUS</h2>
<p>Return exit code 1 if the ini file is incompatible with the current version of emccalib.</p> <h2>SEE ALSO</h2>
<p><b>linuxcnc</b>(1)</p> <h2>AUTHOR</h2>
<p>Original version by Petter Reinholdtsen as part of the LinuxCNC project. Improvements by several other members of the LinuxCNC development team.</p> <h2>COPYRIGHT</h2>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
