---
title: "io(1)"
name: "io"
section: "1"
letter: "i"
url: "/docs/linux/man/1-io/"
description: "iocontrol – interacts with HAL or G-code in non-realtime"
---

<p>iocontrol – interacts with HAL or G-code in non-realtime</p>
 <h2>SYNOPSIS</h2>
<pre><code>[EMCIO]
EMCIO = io</code></pre><h2>DESCRIPTION</h2>
<p>I/O control handles I/O tasks like coolant, toolchange, E-stop and lube. The signals are turned on and off in non-realtime with G-code or in the case of E-stop in HAL.</p>
<p>The following pins are created by the non-realtime IO controller, usually found in $LINUXCNC_HOME/bin/io</p>
<p>iocontrol is a non-realtime process - if you have strict timing requirements or simply need more I/O, consider using the realtime synchronized I/O provided by <b>motion</b>(9) instead.</p>
<p>The INI file is searched for in the directory from which halcmd was run, unless an absolute path is specified.</p>
 <h2>PINS</h2>
<dl> 
<dt><b>iocontrol.0.coolant-flood</b></dt> 
<dd>(Bit, Out) TRUE when flood coolant is requested.  </dd> 
<dt><b>iocontrol.0.coolant-mist</b></dt> 
<dd>(Bit, Out) TRUE when mist coolant is requested.  </dd> 
<dt><b>iocontrol.0.emc-enable-in</b></dt> 
<dd>(Bit, In) Should be driven FALSE when an external E-stop condition exists.  </dd> 
<dt><b>iocontrol.0.lube</b></dt> 
<dd>(Bit, Out) TRUE when lube is requested. This pin gets driven True when the controller comes out of E-stop, and when the &quot;Lube On&quot; command gets sent to the controller. It gets driven False when the controller goes into E-stop, and when the &quot;Lube Off&quot; command gets sent to the controller.  </dd> 
<dt><b>iocontrol.0.lube_level</b></dt> 
<dd>(Bit, In) Should be driven FALSE when lubrication tank is empty.  </dd> 
<dt><b>iocontrol.0.tool-change</b></dt> 
<dd>(Bit, Out) TRUE when a tool change is requested.  </dd> 
<dt><b>iocontrol.0.tool-changed</b></dt> 
<dd>(Bit, In) Should be driven TRUE when a tool change is completed.  </dd> 
<dt><b>iocontrol.0.tool-number</b></dt> 
<dd>(s32, Out) Current tool number.  </dd> 
<dt><b>iocontrol.0.tool-prep-number</b></dt> 
<dd>(s32, Out) The number of the next tool, from the RS274NGC T-word.  </dd> 
<dt><b>iocontrol.0.tool-prep-pocket</b></dt> 
<dd>(s32, Out) This is the pocket number (location in the tool storage mechanism) of the tool requested by the most recent T-word.  </dd> 
<dt><b>iocontrol.0.tool-prepare</b></dt> 
<dd>(Bit, Out) TRUE when a T<i>n</i> tool prepare is requested.  </dd> 
<dt><b>iocontrol.0.tool-prepared</b></dt> 
<dd>(Bit, In) Should be driven TRUE when a tool prepare is completed.  </dd> 
<dt><b>iocontrol.0.user-enable-out</b></dt> 
<dd>(Bit, Out) FALSE when an internal E-stop condition exists.  </dd> 
<dt><b>iocontrol.0.user-request-enable</b></dt> 
<dd>(Bit, Out) TRUE when the user has requested that E-stop be cleared.  </dd> 
<dt><b>iocontrol.0.tool-prep-index</b></dt> 
<dd>(s32, Out) IO's internal array index of the prepped tool requested by the most recent T-word. 0 if no tool is prepped. On Random toolchanger machines this is the tool's pocket number (ie, the same as the tool-prep-pocket pin), on Non-random toolchanger machines this is a small integer corresponding to the tool's location in the internal representation of the tool table. This parameter returns to 0 after a successful tool change (M6).  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io</b>(1) <b>iov2</b>(1) <b>motion</b>(9)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs at <a href="https://github.com/LinuxCNC/linuxcnc/issues">https://github.com/LinuxCNC/linuxcnc/issues</a></p> <h2>AUTHOR</h2>
<p>Derived from a work by Fred Proctor &amp; Will Shackleford.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004 the LinuxCNC project. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
