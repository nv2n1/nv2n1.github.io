---

title: "ice-insight(1)"
name: "ice-insight"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ice-insight/"
description: "ice-gdb – JTAG ICE frontend for avr-gdb ice-insight – JTAG ICE frontend for avr-insight"
---

<p>ice-gdb – JTAG ICE frontend for avr-gdb <br/> ice-insight - JTAG ICE frontend for avr-insight</p> <h2>SYNOPSIS</h2>
<pre><code>ice-gdb/ice-insight [--debugger debugger] [--capture] [--ignore-intr] [--external] [gdb_arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>ice-gdb</b> (respectively <b>ice-insight</b>) starts <b>avr-gdb</b> (respectively <b>avr-insight</b>) and <b>avarice</b> to do on-chip debugging on Atmel AVR processors using their JTAG-based on-chip debug facilities, via the Atmel JTAG ICE pod.</p>
<p>The executable for the program being debugged is downloaded to the processor unless the <b>--capture</b> option is specified. A number of extra commands are available within gdb when started, see their description in NEW GDB COMMANDS below. Restrictions on debugging with the JTAG ICE pod are discussed in more detail in DEBUGGING WITH JTAG ICE below.</p>
<p>The arguments passed to <b>avarice</b> include the value of the <b>AVARICE_ARGS</b> environment variable. This is typically used to specify the serial port to which the JTAG ICE pod is connected by setting <b>AVARICE_ARGS</b> to &quot;-j &lt;serial port name&gt;&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debugger debugger_command</b></dt> 
<dd>Specify a different debugger than avr-gdb (or avr-insight). This other debugger should behave similarly to gdb.</dd> 
<dt><b>--capture</b></dt> 
<dd>Don't download the executable being debugged to the mote, just interrupt the current program and assume that it matches the executable passed to <b>ice-gdb</b>. This is similar to &quot;attaching&quot; to a running program within gdb.</dd> 
<dt><b>--ignore-intr</b></dt> 
<dd>Pass the <b>--ignore-intr</b> option to <b>avarice</b>. The single-step commands in gdb (s, n) will then &quot;step over&quot; interrupt handlers (i.e., if an interrupt occurs, execution will resume for the duration of the interrupt).</dd> 
<dt><b>--external</b></dt> 
<dd>Do not start <b>avarice</b>. Instead, <b>avr-gdb</b> will attempt to connect to an already running <b>avarice</b> on port localhost:6423.</dd>
</dl> <h2>NEW GDB COMMANDS</h2>
<dl> 
<dt><b>ice-restart</b></dt> 
<dd>Restart avarice.</dd> 
<dt><b>ice-load filename</b></dt> 
<dd>Download executable filename to the Atmel processor and start debugging it (this replaces the gdb <b>load</b> command).</dd> 
<dt><b>target-ice</b></dt> 
<dd>Connect to a copy of <b>avarice</b> running on port localhost:6423.</dd>
</dl> <h2>DEBUGGING WITH JTAG ICE</h2>
<p>The JTAG ICE debugging environment has a few restrictions and changes:</p>
<ul> <li>No &quot;soft&quot; breakpoints, and only three hardware breakpoints. The break command sets hardware breakpoints. The easiest way to deal with this restriction is to enable and disable breakpoints as needed.</li> <li>Two 1-byte hardware watchpoints (but each hardware watchpoint takes away one hardware breakpoint). If you set a watchpoint on a variable which takes more than one byte, execution will be abysmally slow. Instead it is better to do the following:  </li>
</ul>
<p>watch *(char *)&amp;myvariable</p>
<dl> 
 
<dd>which watches the least significant byte of <b>myvariable</b>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>The Atmel AVR processors have a Harvard architecture (separate code and data buses). To distinguish data address 0 from code address 0, <b>avr-gdb</b> adds 0x800000 to all data addresses. Bear this in mind when examining printed pointers, or when passing absolute addresses to gdb commands.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>AVARICE_ARGS</b></dt> 
<dd>Extra arguments to pass to <b>avarice</b> at startup.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gdb/">gdb</a>(1), <a href="/docs/linux/man/1-insight/">insight</a>(1).</p> <h2>BUGS</h2>
<p>On Windows, the <b>ice-gdb</b> and <b>ice-insight</b> commands only work in the <b>cygwin</b> environment. They do not work with the <b>mingw</b> environment.</p>
