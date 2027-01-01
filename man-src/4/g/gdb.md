---
title: "gdb(4)"
name: "gdb"
section: "4"
letter: "g"
url: "/docs/linux/man/4-gdb/"
description: "gdb – external kernel debugger"
---

<p><code>gdb</code> – external kernel debugger</p> <h2>SYNOPSIS</h2>
<pre><code>makeoptions DEBUG=-g
options DDB</code></pre><h2>DESCRIPTION</h2>
<p>The <code>gdb</code> kernel debugger is a variation of <a href="/docs/linux/man/1-gdb/">gdb</a>(1) which understands some aspects of the FreeBSD kernel environment. It can be used in a number of ways:</p>
<ul> <li>It can be used to examine the memory of the processor on which it runs.</li> <li>It can be used to analyse a processor dump after a panic.</li> <li>It can be used to debug another system interactively via a serial or firewire link. In this mode, the processor can be stopped and single stepped.</li> <li>With a firewire link, it can be used to examine the memory of a remote system without the participation of that system. In this mode, the processor cannot be stopped and single stepped, but it can be of use when the remote system has crashed and is no longer responding.</li>
</ul>
<p>When used for remote debugging, <code>gdb</code> requires the presence of the ddb(4) kernel debugger. Commands exist to switch between <code>gdb</code> and ddb(4).</p> <h2>PREPARING FOR DEBUGGING</h2>
<p>When debugging kernels, it is practically essential to have built a kernel with debugging symbols (<code>makeoptions DEBUG=-g</code>). It is easiest to perform operations from the kernel build directory, by default /usr/obj/usr/src/sys/GENERIC.</p>
<p>First, ensure you have a copy of the debug macros in the directory:</p>

<p><code>make gdbinit</code></p>
<p>This command performs some transformations on the macros installed in /usr/src/tools/debugscripts to adapt them to the local environment.</p> <h3>Inspecting the environment of the local machine</h3>
<p>To look at and change the contents of the memory of the system you are running on,</p>

<p><code>gdb -k -wcore kernel.debug /dev/mem</code></p>
<p>In this mode, you need the <code>-k</code> flag to indicate to <a href="/docs/linux/man/1-gdb/">gdb</a>(1) that the “dump file” /dev/mem is a kernel data file. You can look at live data, and if you include the <code>-wcore</code> option, you can change it at your peril. The system does not stop (obviously), so a number of things will not work. You can set breakpoints, but you cannot “continue” execution, so they will not work.</p> <h3>Debugging a crash dump</h3>
<p>By default, crash dumps are stored in the directory /var/crash. Investigate them from the kernel build directory with:</p>

<p><code>gdb -k kernel.debug /var/crash/vmcore.29</code></p>
<p>In this mode, the system is obviously stopped, so you can only look at it.</p> <h3>Debugging a live system with a remote link</h3>
<p>In the following discussion, the term “local system” refers to the system running the debugger, and “remote system” refers to the live system being debugged.</p>
<p>To debug a live system with a remote link, the kernel must be compiled with the option <code>options DDB</code>. The option <code>options BREAK_TO_DEBUGGER</code> enables the debugging machine stop the debugged machine once a connection has been established by pressing ‘<code>^C</code>’.</p> <h3>Debugging a live system with a remote serial link</h3>
<p>When using a serial port for the remote link on the i386 platform, the serial port must be identified by setting the flag bit <code>0x80</code> for the specified interface. Generally, this port will also be used as a serial console (flag bit <code>0x10</code>), so the entry in /boot/device.hints should be:</p>

<p><code>hint.sio.0.flags=&quot;0x90&quot;</code></p> <h3>Debugging a live system with a remote firewire link</h3>
<p>As with serial debugging, to debug a live system with a firewire link, the kernel must be compiled with the option <code>options DDB</code>.</p>
<p>A number of steps must be performed to set up a firewire link:</p>
<ul> <li>Ensure that both systems have firewire(4) support, and that the kernel of the remote system includes the dcons(4) and dcons_crom(4) drivers. If they are not compiled into the kernel, load the KLDs:  <p><code>kldload firewire</code></p> <p>On the remote system only:</p> <pre>kldload dcons
kldload dcons_crom</pre> <p>You should see something like this in the dmesg(8) output of the remote system:</p> <pre>fwohci0: BUS reset
fwohci0: node_id=0x8800ffc0, gen=2, non CYCLEMASTER mode
firewire0: 2 nodes, maxhop &lt;= 1, cable IRM = 1
firewire0: bus manager 1
firewire0: New S400 device ID:00c04f3226e88061
dcons_crom0: &lt;dcons configuration ROM&gt; on firewire0
dcons_crom0: bus_addr 0x22a000</pre> <p>It is a good idea to load these modules at boot time with the following entry in /boot/loader.conf:</p>  <p><code>dcons_crom_enable=&quot;YES&quot;</code></p> <p>This ensures that all three modules are loaded. There is no harm in loading dcons(4) and dcons_crom(4) on the local system, but if you only want to load the firewire(4) module, include the following in /boot/loader.conf:</p>  <p><code>firewire_enable=&quot;YES&quot;</code></p> </li> <li>Next, use fwcontrol(8) to find the firewire node corresponding to the remote machine. On the local machine you might see: <pre># fwcontrol
2 devices (info_len=2)
node        EUI64        status
   1  0x00c04f3226e88061      0
   0  0x000199000003622b      1</pre> <p>The first node is always the local system, so in this case, node 0 is the remote system. If there are more than two systems, check from the other end to find which node corresponds to the remote system. On the remote machine, it looks like this:</p> <pre># fwcontrol
2 devices (info_len=2)
node        EUI64        status
   0  0x000199000003622b      0
   1  0x00c04f3226e88061      1</pre> </li> <li>Next, establish a firewire connection with dconschat(8):  <p><code>dconschat -br -G 5556 -t 0x000199000003622b</code></p> <p><code>0x000199000003622b</code> is the EUI64 address of the remote node, as determined from the output of fwcontrol(8) above. When started in this manner, dconschat(8) establishes a local tunnel connection from port <code>localhost:5556</code> to the remote debugger. You can also establish a console port connection with the <code>-C</code> option to the same invocation dconschat(8). See the dconschat(8) manpage for further details.</p> <p>The dconschat(8) utility does not return control to the user. It displays error messages and console output for the remote system, so it is a good idea to start it in its own window.</p> </li> <li>Finally, establish connection: <pre># gdb kernel.debug
GNU gdb 5.2.1 (FreeBSD)
<i>(political statements omitted)</i>
Ready to go.  Enter 'tr' to connect to the remote target
with /dev/cuau0, 'tr /dev/cuau1' to connect to a different port
or 'trf portno' to connect to the remote target with the firewire
interface.  portno defaults to 5556.

Type 'getsyms' after connection to load kld symbols.

If you are debugging a local system, you can use 'kldsyms' instead
to load the kld symbols.  That is a less obnoxious interface.
(gdb) trf
0xc21bd378 in ?? ()</pre> <p>The <code>trf</code> macro assumes a connection on port 5556. If you want to use a different port (by changing the invocation of dconschat(8) above), use the <code>tr</code> macro instead. For example, if you want to use port 4711, run dconschat(8) like this:</p>  <p><code>dconschat -br -G 4711 -t 0x000199000003622b</code></p> <p>Then establish connection with:</p> <pre>(gdb) tr localhost:4711
0xc21bd378 in ?? ()</pre> </li>
</ul> <h3>Non-cooperative debugging a live system with a remote firewire link</h3>
<p>In addition to the conventional debugging via firewire described in the previous section, it is possible to debug a remote system without its cooperation, once an initial connection has been established. This corresponds to debugging a local machine using /dev/mem. It can be very useful if a system crashes and the debugger no longer responds. To use this method, set the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables <var>hw.firewire.fwmem.eui64_hi</var> and <var>hw.firewire.fwmem.eui64_lo</var> to the upper and lower halves of the EUI64 ID of the remote system, respectively. From the previous example, the remote machine shows:</p> <pre># fwcontrol
2 devices (info_len=2)
node        EUI64        status
   0  0x000199000003622b      0
   1  0x00c04f3226e88061      1</pre> <p>Enter:</p> <pre># sysctl -w hw.firewire.fwmem.eui64_hi=0x00019900
hw.firewire.fwmem.eui64_hi: 0 -&gt; 104704
# sysctl -w hw.firewire.fwmem.eui64_lo=0x0003622b
hw.firewire.fwmem.eui64_lo: 0 -&gt; 221739</pre> <p>Note that the variables must be explicitly stated in hexadecimal. After this, you can examine the remote machine's state with the following input:</p> <pre># gdb -k kernel.debug /dev/fwmem0.0
GNU gdb 5.2.1 (FreeBSD)
<i>(messages omitted)</i>
Reading symbols from /boot/kernel/dcons.ko...done.
Loaded symbols for /boot/kernel/dcons.ko
Reading symbols from /boot/kernel/dcons_crom.ko...done.
Loaded symbols for /boot/kernel/dcons_crom.ko
#0  sched_switch (td=0xc0922fe0) at /usr/src/sys/kern/sched_4bsd.c:621
0xc21bd378 in ?? ()</pre> <p>In this case, it is not necessary to load the symbols explicitly. The remote system continues to run.</p> <h2>COMMANDS</h2>
<p>The user interface to <code>gdb</code> is via <a href="/docs/linux/man/1-gdb/">gdb</a>(1), so <a href="/docs/linux/man/1-gdb/">gdb</a>(1) commands also work. This section discusses only the extensions for kernel debugging that get installed in the kernel build directory.</p> <h3>Debugging environment</h3>
<p>The following macros manipulate the debugging environment:</p>
<dl> 
<dt><code>ddb</code></dt> 
<dd>Switch back to ddb(4). This command is only meaningful when performing remote debugging.</dd> 
<dt><code>getsyms</code></dt> 
<dd>Display <code>kldstat</code> information for the target machine and invite user to paste it back in. This is required because <code>gdb</code> does not allow data to be passed to shell scripts. It is necessary for remote debugging and crash dumps; for local memory debugging use <code>kldsyms</code> instead.</dd> 
<dt><code>kldsyms</code></dt> 
<dd>Read in the symbol tables for the debugging machine. This does not work for remote debugging and crash dumps; use <code>getsyms</code> instead.</dd> 
<dt><code>tr</code> <var>interface</var></dt> 
<dd>Debug a remote system via the specified serial or firewire interface.</dd> 
<dt><code>tr0</code></dt> 
<dd>Debug a remote system via serial interface /dev/cuau0.</dd> 
<dt><code>tr1</code></dt> 
<dd>Debug a remote system via serial interface /dev/cuau1.</dd> 
<dt><code>trf</code></dt> 
<dd>Debug a remote system via firewire interface at default port 5556.</dd>
</dl>
<p>The commands <code>tr0</code>, <code>tr1</code> and <code>trf</code> are convenience commands which invoke <code>tr</code>.</p> <h3>The current process environment</h3>
<p>The following macros are convenience functions intended to make things easier than the standard <a href="/docs/linux/man/1-gdb/">gdb</a>(1) commands.</p>
<dl> 
<dt><code>f0</code></dt> 
<dd>Select stack frame 0 and show assembler-level details.</dd> 
<dt><code>f1</code></dt> 
<dd>Select stack frame 1 and show assembler-level details.</dd> 
<dt><code>f2</code></dt> 
<dd>Select stack frame 2 and show assembler-level details.</dd> 
<dt><code>f3</code></dt> 
<dd>Select stack frame 3 and show assembler-level details.</dd> 
<dt><code>f4</code></dt> 
<dd>Select stack frame 4 and show assembler-level details.</dd> 
<dt><code>f5</code></dt> 
<dd>Select stack frame 5 and show assembler-level details.</dd> 
<dt><code>xb</code></dt> 
<dd>Show 12 words in hex, starting at current <var>ebp</var> value.</dd> 
<dt><code>xi</code></dt> 
<dd>List the next 10 instructions from the current <var>eip</var> value.</dd> 
<dt><code>xp</code></dt> 
<dd>Show the register contents and the first four parameters of the current stack frame.</dd> 
<dt><code>xp0</code></dt> 
<dd>Show the first parameter of current stack frame in various formats.</dd> 
<dt><code>xp1</code></dt> 
<dd>Show the second parameter of current stack frame in various formats.</dd> 
<dt><code>xp2</code></dt> 
<dd>Show the third parameter of current stack frame in various formats.</dd> 
<dt><code>xp3</code></dt> 
<dd>Show the fourth parameter of current stack frame in various formats.</dd> 
<dt><code>xp4</code></dt> 
<dd>Show the fifth parameter of current stack frame in various formats.</dd> 
<dt><code>xs</code></dt> 
<dd>Show the last 12 words on stack in hexadecimal.</dd> 
<dt><code>xxp</code></dt> 
<dd>Show the register contents and the first ten parameters.</dd> 
<dt><code>z</code></dt> 
<dd>Single step 1 instruction (over calls) and show next instruction.</dd> 
<dt><code>zs</code></dt> 
<dd>Single step 1 instruction (through calls) and show next instruction.</dd>
</dl> <h3>Examining other processes</h3>
<p>The following macros access other processes. The <code>gdb</code> debugger does not understand the concept of multiple processes, so they effectively bypass the entire <code>gdb</code> environment.</p>
<dl> 
<dt><code>btp</code> <var>pid</var></dt> 
<dd>Show a backtrace for the process <var>pid</var>.</dd> 
<dt><code>btpa</code></dt> 
<dd>Show backtraces for all processes in the system.</dd> 
<dt><code>btpp</code></dt> 
<dd>Show a backtrace for the process previously selected with <code>defproc</code>.</dd> 
<dt><code>btr</code> <var>ebp</var></dt> 
<dd>Show a backtrace from the <var>ebp</var> address specified.</dd> 
<dt><code>defproc</code> <var>pid</var></dt> 
<dd>Specify the PID of the process for some other commands in this section.</dd> 
<dt><code>fr</code> <var>frame</var></dt> 
<dd>Show frame <var>frame</var> of the stack of the process previously selected with <code>defproc</code>.</dd> 
<dt><code>pcb</code> <var>proc</var></dt> 
<dd>Show some PCB contents of the process <var>proc</var>.</dd>
</dl> <h3>Examining data structures</h3>
<p>You can use standard <a href="/docs/linux/man/1-gdb/">gdb</a>(1) commands to look at most data structures. The macros in this section are convenience functions which typically display the data in a more readable format, or which omit less interesting parts of the structure.</p>
<dl> 
<dt><code>bp</code></dt> 
<dd>Show information about the buffer header pointed to by the variable <var>bp</var> in the current frame.</dd> 
<dt><code>bpd</code></dt> 
<dd>Show the contents (<var>char *</var>) of <var>bp-&gt;data</var> in the current frame.</dd> 
<dt><code>bpl</code></dt> 
<dd>Show detailed information about the buffer header (<var>struct bp</var>) pointed at by the local variable <var>bp</var>.</dd> 
<dt><code>bpp</code> <var>bp</var></dt> 
<dd>Show summary information about the buffer header (<var>struct bp</var>) pointed at by the parameter <var>bp</var>.</dd> 
<dt><code>bx</code></dt> 
<dd>Print a number of fields from the buffer header pointed at in by the pointer <var>bp</var> in the current environment.</dd> 
<dt><code>vdev</code></dt> 
<dd>Show some information of the <var>vnode</var> pointed to by the local variable <var>vp</var>.</dd>
</dl> <h3>Miscellaneous macros</h3>
<dl> 
<dt><code>checkmem</code></dt> 
<dd>Check unallocated memory for modifications. This assumes that the kernel has been compiled with <code>options DIAGNOSTIC</code>. This causes the contents of free memory to be set to <code>0xdeadc0de</code>.</dd> 
<dt><code>dmesg</code></dt> 
<dd>Print the system message buffer. This corresponds to the dmesg(8) utility. This macro used to be called <code>msgbuf</code>. It can take a very long time over a serial line, and it is even slower via firewire or local memory due to inefficiencies in <code>gdb</code>. When debugging a crash dump or over firewire, it is not necessary to start <code>gdb</code> to access the message buffer: instead, use an appropriate variation of <pre>dmesg -M /var/crash/vmcore.0 -N kernel.debug
dmesg -M /dev/fwmem0.0 -N kernel.debug</pre> </dd> 
<dt><code>kldstat</code></dt> 
<dd>Equivalent of the kldstat(8) utility without options.</dd> 
<dt><code>pname</code></dt> 
<dd>Print the command name of the current process.</dd> 
<dt><code>ps</code></dt> 
<dd>Show process status. This corresponds in concept, but not in appearance, to the <a href="/docs/linux/man/1-ps/">ps</a>(1) utility. When debugging a crash dump or over firewire, it is not necessary to start <code>gdb</code> to display the <a href="/docs/linux/man/1-ps/">ps</a>(1) output: instead, use an appropriate variation of <pre>ps -M /var/crash/vmcore.0 -N kernel.debug
ps -M /dev/fwmem0.0 -N kernel.debug</pre> </dd> 
<dt><code>y</code></dt> 
<dd>Kludge for writing macros. When writing macros, it is convenient to paste them back into the <code>gdb</code> window. Unfortunately, if the macro is already defined, <code>gdb</code> insists on asking  <p><code>Redefine foo?</code></p> <p>It will not give up until you answer ‘<code>y</code>’. This command is that answer. It does nothing else except to print a warning message to remind you to remove it again.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gdb/">gdb</a>(1), <a href="/docs/linux/man/1-ps/">ps</a>(1), ddb(4), firewire(4), dconschat(8), dmesg(8), fwcontrol(8), kldload(8)</p> <h2>AUTHORS</h2>
<p>This man page was written by Greg Lehey &lt;<a href="mailto:grog@FreeBSD.org">grog@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The <a href="/docs/linux/man/1-gdb/">gdb</a>(1) debugger was never designed to debug kernels, and it is not a very good match. Many problems exist.</p>
<p>The <code>gdb</code> implementation is very inefficient, and many operations are slow.</p>
<p>Serial debugging is even slower, and race conditions can make it difficult to run the link at more than 9600 bps. Firewire connections do not have this problem.</p>
<p>The debugging macros “just grew.” In general, the person who wrote them did so while looking for a specific problem, so they may not be general enough, and they may behave badly when used in ways for which they were not intended, even if those ways make sense.</p>
<p>Many of these commands only work on the ia32 architecture.</p>
