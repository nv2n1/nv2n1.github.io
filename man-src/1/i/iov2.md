---
title: "iov2(1)"
name: "iov2"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iov2/"
description: "iov2 – interacts with HAL or G-code in non-realtime"
---

<p>iov2 – interacts with HAL or G-code in non-realtime</p> <h2>SYNOPSIS</h2>
<pre><code>[EMCIO]
EMCIO = iov2</code></pre><h2>DESCRIPTION</h2>
<p>I/O control handles I/O tasks like coolant, toolchange, E-stop and lube. The signals are turned on and off in non-realtime with G-code or in the case of E-stop in HAL. <br/> I/O Control V2 (iov2) adds more toolchager support for communication with the toolchanger.</p>
<p>Whether <b>io</b> or <b>iov2</b> is used can be chosen in the [EMCIO] section of the INI file.</p>
 <h2>Pins</h2> <h3>Basic pins</h3>
<dl> 
<dt><b>iocontrol.0.coolant-flood</b></dt> 
<dd>(Bit, Out) TRUE when flood coolant is requested.  </dd> 
<dt><b>iocontrol.0.coolant-mist</b></dt> 
<dd>(Bit, Out) TRUE when mist coolant is requested.  </dd> 
<dt><b>iocontrol.0.emc-enable-in</b></dt> 
<dd>(Bit, In) Should be driven FALSE when an external estop condition exists.  </dd> 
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
<dd>(Bit, Out) FALSE when an internal estop condition exists.  </dd> 
<dt><b>iocontrol.0.user-request-enable</b></dt> 
<dd>(Bit, Out) TRUE when the user has requested that estop be cleared.   </dd>
</dl> <h3>Additional IO v2 pins</h3>
<p><b>iocontrol.0.emc-abort</b> <b>(BIT,OUT) Signals emc-originated abort to toolchanger.</b></p>
<dl> 
<dt><b>iocontrol.0.emc-abort-ack</b></dt> 
<dd>(BIT,IN) Acknowledge line from toolchanger for previous signal, or jumpered to abort-tool-change if not used in toolchanger. NB: after signaling an emc-abort, iov2 will block until emc-abort-ack is raised.</dd> 
<dt><b>iocontrol.0.emc-reason</b></dt> 
<dd>(S32,OUT) Convey cause for EMC-originated abort to toolchanger. Usage: UI informational. Valid during emc-abort True.</dd> 
<dt><b>iocontrol.0.start-change</b></dt> 
<dd>(BIT,OUT) Asserted at the very beginning of an M6 operation, before any spindle-off, quill-up, or move-to-toolchange-position operations are executed.</dd> 
<dt><b>iocontrol.0.start-change-ack</b></dt> 
<dd>(BIT,IN) Acknowledgment line for start-change.</dd> 
<dt><b>iocontrol.0.toolchanger-fault</b></dt> 
<dd>(BIT,IN) Toolchanger signals fault. This line is contionuously monitored. A fault toggles a flag in iocontrol which is reflected in the toolchanger-faulted pin.</dd> 
<dt><b>iocontrol.0.toolchanger-fault-ack</b></dt> 
<dd>(BIT,OUT) Handshake line for above signal. Will be set by iov2 after above fault line True is recognized and deasserted when toolchanger-fault drops. Toolchanger is free to interpret the ack; reading the -ack lines assures fault has been received and acted upon.</dd> 
<dt><b>iocontrol.0.toolchanger-reason</b></dt> 
<dd>(S32,IN) Convey reason code for toolchanger-originated fault to iov2. Usage</dd> 
<dt><b>iocontrol.0.toolchanger-faulted</b></dt> 
<dd>(BIT,OUT) Signals toolchanger-notify line has toggled and toolchanger-reason-code was in the fault range. Next M6 will abort.</dd> 
<dt><b>iocontrol.0.toolchanger-clear-fault</b></dt> 
<dd>(BIT,IN) Resets TC fault condition. Deasserts toolchanger-faulted if toolchanger-notify is line False. Usage: UI - e.g. clear fault condition button.</dd> 
<dt><b>iocontrol.0.state</b></dt> 
<dd>(S32,OUT) Debugging pin reflecting internal state.  </dd>
</dl>
<p>See <a href="http://wiki.linuxcnc.org/cgi-bin/wiki.pl?ToolchangerProtocolProposal">http://wiki.linuxcnc.org/cgi-bin/wiki.pl?ToolchangerProtocolProposal</a> for additional information.</p>

 <h2>SEE ALSO</h2>
<p><b>io</b>(1) <b>iocontrol</b>(1) <b>LinuxCNC(1)</b></p>

 <h2>REPORTING BUGS</h2>
<p>Report bugs at <a href="https://github.com/LinuxCNC/linuxcnc/issues">https://github.com/LinuxCNC/linuxcnc/issues</a></p> <h2>AUTHOR</h2>
<p>Derived from a work by Fred Proctor &amp; Will Shackleford. <br/> Rework &amp; adding v2 protocol support by Michael Haberler.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011 Michael Haberler. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
