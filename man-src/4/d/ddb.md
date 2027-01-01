---
title: "ddb(4)"
name: "ddb"
section: "4"
letter: "d"
url: "/docs/linux/man/4-ddb/"
description: "ddb – interactive kernel debugger"
---

<p><code>ddb</code> – interactive kernel debugger</p> <h2>SYNOPSIS</h2>
<p>In order to enable kernel debugging facilities include:</p><p>options KDB options DDB</p><p>To prevent activation of the debugger on kernel panic(9):</p><p>options KDB_UNATTENDED</p><p>In order to print a stack trace of the current thread on the console for a panic:</p><p>options KDB_TRACE</p><p>To print the numerical value of symbols in addition to the symbolic representation, define:</p><p>options DDB_NUMSYM</p><p>To enable the <a href="/docs/linux/man/1-gdb/">gdb</a>(1) backend, so that remote debugging with kgdb(1) is possible, include:</p><p>options GDB</p><h2>DESCRIPTION</h2>
<p>The <code>ddb</code> kernel debugger is an interactive debugger with a syntax inspired by <a href="/docs/linux/man/1-gdb/">gdb</a>(1). If linked into the running kernel, it can be invoked locally with the ‘<code>debug</code>’ keymap(5) action. The debugger is also invoked on kernel panic(9) if the <var>debug.debugger_on_panic</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIB variable is set non-zero, which is the default unless the <code>KDB_UNATTENDED</code> option is specified.</p>
<p>The current location is called <var>dot</var>. The <var>dot</var> is displayed with a hexadecimal format at a prompt. The commands <code>examine</code> and <code>write</code> update <var>dot</var> to the address of the last line examined or the last location modified, and set <var>next</var> to the address of the next location to be examined or changed. Other commands do not change <var>dot</var>, and set <var>next</var> to be the same as <var>dot</var>.</p>
<p>The general command syntax is: <var>command</var>[<code>/</code><var>modifier</var>] [<var>addr</var>][,<var>count</var>]</p>
<p>A blank line repeats the previous command from the address <var>next</var> with count 1 and no modifiers. Specifying <var>addr</var> sets <var>dot</var> to the address. Omitting <var>addr</var> uses <var>dot</var>. A missing <var>count</var> is taken to be 1 for printing commands or infinity for stack traces. A <var>count</var> of -1 is equivalent to a missing <var>count</var>. Options that are supplied but not supported by the given <var>command</var> are usually ignored.</p>
<p>The <code>ddb</code> debugger has a pager feature (like the <a href="/docs/linux/man/1-more/">more</a>(1) command) for the output. If an output line exceeds the number set in the <var>lines</var> variable, it displays “<code>--More--</code>” and waits for a response. The valid responses for it are:</p>

<dl> 
<dt><code>SPC</code></dt> 
<dd>one more page</dd> 
<dt><code>RET</code></dt> 
<dd>one more line</dd> 
<dt><code>q</code></dt> 
<dd>abort the current command, and return to the command input mode</dd>
</dl>
<p>Finally, <code>ddb</code> provides a small (currently 10 items) command history, and offers simple <code>emacs</code>-style command line editing capabilities. In addition to the <code>emacs</code> control keys, the usual ANSI arrow keys may be used to browse through the history buffer, and move the cursor within the current line.</p> <h2>COMMANDS</h2>
<dl> 
<dt><code>examine</code>[<code>/</code><code>AISabcdghilmorsuxz ...</code>] [<var>addr</var>][,<var>count</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>x</code>[<code>/</code><code>AISabcdghilmorsuxz ...</code>] [<var>addr</var>][,<var>count</var>]</dt> 
<dd>Display the addressed locations according to the formats in the modifier. Multiple modifier formats display multiple locations. If no format is specified, the last format specified for this command is used. <p>The format characters are:</p> <dl> 
<dt><code>b</code></dt> 
<dd>look at by bytes (8 bits)</dd> 
<dt><code>h</code></dt> 
<dd>look at by half words (16 bits)</dd> 
<dt><code>l</code></dt> 
<dd>look at by long words (32 bits)</dd> 
<dt><code>g</code></dt> 
<dd>look at by quad words (64 bits)</dd> 
<dt><code>a</code></dt> 
<dd>print the location being displayed</dd> 
<dt><code>A</code></dt> 
<dd>print the location with a line number if possible</dd> 
<dt><code>x</code></dt> 
<dd>display in unsigned hex</dd> 
<dt><code>z</code></dt> 
<dd>display in signed hex</dd> 
<dt><code>o</code></dt> 
<dd>display in unsigned octal</dd> 
<dt><code>d</code></dt> 
<dd>display in signed decimal</dd> 
<dt><code>u</code></dt> 
<dd>display in unsigned decimal</dd> 
<dt><code>r</code></dt> 
<dd>display in current radix, signed</dd> 
<dt><code>c</code></dt> 
<dd>display low 8 bits as a character. Non-printing characters are displayed as an octal escape code (e.g., ‘<code>\000</code>’).</dd> 
<dt><code>s</code></dt> 
<dd>display the null-terminated string at the location. Non-printing characters are displayed as octal escapes.</dd> 
<dt><code>m</code></dt> 
<dd>display in unsigned hex with character dump at the end of each line. The location is also displayed in hex at the beginning of each line.</dd> 
<dt><code>i</code></dt> 
<dd>display as an instruction</dd> 
<dt><code>I</code></dt> 
<dd>display as an instruction with possible alternate formats depending on the machine. On i386, this selects the alternate format for the instruction decoding (16 bits in a 32-bit code segment and vice versa).</dd> 
<dt><code>S</code></dt> 
<dd>display a symbol name for the pointer stored at the address</dd> </dl>  </dd> 
<dt><code>xf</code></dt> 
<dd>Examine forward: execute an <code>examine</code> command with the last specified parameters to it except that the next address displayed by it is used as the start address.  </dd> 
<dt><code>xb</code></dt> 
<dd>Examine backward: execute an <code>examine</code> command with the last specified parameters to it except that the last start address subtracted by the size displayed by it is used as the start address.  </dd> 
<dt><code>print</code>[<code>/</code><code>acdoruxz</code>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>p</code>[<code>/</code><code>acdoruxz</code>]</dt> 
<dd>Print <var>addr</var>s according to the modifier character (as described above for <code>examine</code>). Valid formats are: <code>a</code>, <code>x</code>, <code>z</code>, <code>o</code>, <code>d</code>, <code>u</code>, <code>r</code>, and <code>c</code>. If no modifier is specified, the last one specified to it is used. The argument <var>addr</var> can be a string, in which case it is printed as it is. For example: <pre>print/x &quot;eax = &quot; $eax &quot;\necx = &quot; $ecx &quot;\n&quot;</pre> <p>will print like:</p> <pre>eax = xxxxxx
ecx = yyyyyy</pre>  </dd> 
<dt><code>write</code>[<code>/</code><code>bhl</code>] <var>addr expr1</var> [<var>expr2 ...</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>w</code>[<code>/</code><code>bhl</code>] <var>addr expr1</var> [<var>expr2 ...</var>]</dt> 
<dd>Write the expressions specified after <var>addr</var> on the command line at succeeding locations starting with <var>addr</var>. The write unit size can be specified in the modifier with a letter <code>b</code> (byte), <code>h</code> (half word) or <code>l</code> (long word) respectively. If omitted, long word is assumed. <p><b>Warning</b>: since there is no delimiter between expressions, strange things may happen. It is best to enclose each expression in parentheses.</p>  </dd> 
<dt><code>set</code> <code>$</code><var>variable</var> [<code>=</code>] <var>expr</var></dt> 
<dd>Set the named variable or register with the value of <var>expr</var>. Valid variable names are described below.  </dd> 
<dt><code>break</code>[<code>/</code><code>u</code>] [<var>addr</var>][,<var>count</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>b</code>[<code>/</code><code>u</code>] [<var>addr</var>][,<var>count</var>]</dt> 
<dd>Set a break point at <var>addr</var>. If <var>count</var> is supplied, the <code>continue</code> command will not stop at this break point on the first <var>count</var> - 1 times that it is hit. If the break point is set, a break point number is printed with ‘<code>#</code>’. This number can be used in deleting the break point or adding conditions to it. <p>If the <code>u</code> modifier is specified, this command sets a break point in user address space. Without the <code>u</code> option, the address is considered to be in the kernel space, and a wrong space address is rejected with an error message. This modifier can be used only if it is supported by machine dependent routines.</p> <p><b>Warning</b>: If a user text is shadowed by a normal user space debugger, user space break points may not work correctly. Setting a break point at the low-level code paths may also cause strange behavior.</p>  </dd> 
<dt><code>delete</code> [<var>addr</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>d</code> [<var>addr</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>delete</code> <code>#</code><var>number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>d</code> <code>#</code><var>number</var></dt> 
<dd>Delete the specified break point. The break point can be specified by a break point number with ‘<code>#</code>’, or by using the same <var>addr</var> specified in the original <code>break</code> command, or by omitting <var>addr</var> to get the default address of <var>dot</var>.  </dd> 
<dt><code>watch</code> [<var>addr</var>][,<var>size</var>]</dt> 
<dd>Set a watchpoint for a region. Execution stops when an attempt to modify the region occurs. The <var>size</var> argument defaults to 4. If you specify a wrong space address, the request is rejected with an error message. <p><b>Warning</b>: Attempts to watch wired kernel memory may cause unrecoverable error in some systems such as i386. Watchpoints on user addresses work best.</p>  </dd> 
<dt><code>hwatch</code> [<var>addr</var>][,<var>size</var>]</dt> 
<dd>Set a hardware watchpoint for a region if supported by the architecture. Execution stops when an attempt to modify the region occurs. The <var>size</var> argument defaults to 4. <p><b>Warning</b>: The hardware debug facilities do not have a concept of separate address spaces like the watch command does. Use <code>hwatch</code> for setting watchpoints on kernel address locations only, and avoid its use on user mode address spaces.</p>  </dd> 
<dt><code>dhwatch</code> [<var>addr</var>][,<var>size</var>]</dt> 
<dd>Delete specified hardware watchpoint.  </dd> 
<dt><code>step</code>[<code>/</code><code>p</code>][,<var>count</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>s</code>[<code>/</code><code>p</code>][,<var>count</var>]</dt> 
<dd>Single step <var>count</var> times. If the <code>p</code> modifier is specified, print each instruction at each step. Otherwise, only print the last instruction. <p><b>Warning</b>: depending on machine type, it may not be possible to single-step through some low-level code paths or user space code. On machines with software-emulated single-stepping (e.g., pmax), stepping through code executed by interrupt handlers will probably do the wrong thing.</p>  </dd> 
<dt><code>continue</code>[<code>/</code><code>c</code>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>c</code>[<code>/</code><code>c</code>]</dt> 
<dd>Continue execution until a breakpoint or watchpoint. If the <code>c</code> modifier is specified, count instructions while executing. Some machines (e.g., pmax) also count loads and stores. <p><b>Warning</b>: when counting, the debugger is really silently single-stepping. This means that single-stepping on low-level code may cause strange behavior.</p>  </dd> 
<dt><code>until</code>[<code>/</code><code>p</code>]</dt> 
<dd>Stop at the next call or return instruction. If the <code>p</code> modifier is specified, print the call nesting depth and the cumulative instruction count at each call or return. Otherwise, only print when the matching return is hit.  </dd> 
<dt><code>next</code>[<code>/</code><code>p</code>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>match</code>[<code>/</code><code>p</code>]</dt> 
<dd>Stop at the matching return instruction. If the <code>p</code> modifier is specified, print the call nesting depth and the cumulative instruction count at each call or return. Otherwise, only print when the matching return is hit.  </dd> 
<dt><code>trace</code>[<code>/</code><code>u</code>] [<var>pid</var> | <var>tid</var>][,<var>count</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>t</code>[<code>/</code><code>u</code>] [<var>pid</var> | <var>tid</var>][,<var>count</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>where</code>[<code>/</code><code>u</code>] [<var>pid</var> | <var>tid</var>][,<var>count</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>bt</code>[<code>/</code><code>u</code>] [<var>pid</var> | <var>tid</var>][,<var>count</var>]</dt> 
<dd>Stack trace. The <code>u</code> option traces user space; if omitted, <code>trace</code> only traces kernel space. The optional argument <var>count</var> is the number of frames to be traced. If <var>count</var> is omitted, all frames are printed. <p><b>Warning</b>: User space stack trace is valid only if the machine dependent code supports it.</p>  </dd> 
<dt><code>search</code>[<code>/</code><code>bhl</code>] <var>addr</var> <var>value</var> [<var>mask</var>][,<var>count</var>]</dt> 
<dd>Search memory for <var>value</var>. The optional <var>count</var> argument limits the search.  </dd> 
<dt><code>findstack</code> <var>addr</var></dt> 
<dd>Prints the thread address for a thread kernel-mode stack of which contains the specified address. If the thread is not found, search the thread stack cache and prints the cached stack address. Otherwise, prints nothing.  </dd> 
<dt><code>show</code> <code>all procs</code>[<code>/</code><code>a</code>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>ps</code>[<code>/</code><code>a</code>]</dt> 
<dd>Display all process information. The process information may not be shown if it is not supported in the machine, or the bottom of the stack of the target process is not in the main memory at that time. The <code>a</code> modifier will print command line arguments for each process.  </dd> 
<dt><code>show</code> <code>all trace</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>alltrace</code></dt> 
<dd>Show a stack trace for every thread in the system.  </dd> 
<dt><code>show</code> <code>all ttys</code></dt> 
<dd>Show all TTY's within the system. Output is similar to pstat(8), but also includes the address of the TTY structure.  </dd> 
<dt><code>show</code> <code>all vnets</code></dt> 
<dd>Show the same output as &quot;show vnet&quot; does, but lists all virtualized network stacks within the system.  </dd> 
<dt><code>show</code> <code>allchains</code></dt> 
<dd>Show the same information like &quot;show lockchain&quot; does, but for every thread in the system.  </dd> 
<dt><code>show</code> <code>alllocks</code></dt> 
<dd>Show all locks that are currently held. This command is only available if witness(4) is included in the kernel.  </dd> 
<dt><code>show</code> <code>allpcpu</code></dt> 
<dd>The same as &quot;show pcpu&quot;, but for every CPU present in the system.  </dd> 
<dt><code>show</code> <code>allrman</code></dt> 
<dd>Show information related with resource management, including interrupt request lines, DMA request lines, I/O ports, I/O memory addresses, and Resource IDs.  </dd> 
<dt><code>show</code> <code>apic</code></dt> 
<dd>Dump data about APIC IDT vector mappings.  </dd> 
<dt><code>show</code> <code>breaks</code></dt> 
<dd>Show breakpoints set with the &quot;break&quot; command.  </dd> 
<dt><code>show</code> <code>bio</code> <var>addr</var></dt> 
<dd>Show information about the bio structure <var>struct bio</var> present at <var>addr</var>. See the sys/bio.h header file and g_bio(9) for more details on the exact meaning of the structure fields.  </dd> 
<dt><code>show</code> <code>buffer</code> <var>addr</var></dt> 
<dd>Show information about the buf structure <var>struct buf</var> present at <var>addr</var>. See the sys/buf.h header file for more details on the exact meaning of the structure fields.  </dd> 
<dt><code>show</code> <code>callout</code> <var>addr</var></dt> 
<dd>Show information about the callout structure <var>struct callout</var> present at <var>addr</var>.  </dd> 
<dt><code>show</code> <code>cbstat</code></dt> 
<dd>Show brief information about the TTY subsystem.  </dd> 
<dt><code>show</code> <code>cdev</code></dt> 
<dd>Without argument, show the list of all created cdev's, consisting of devfs node name and struct cdev address. When address of cdev is supplied, show some internal devfs state of the cdev.  </dd> 
<dt><code>show</code> <code>conifhk</code></dt> 
<dd>Lists hooks currently waiting for completion in run_interrupt_driven_config_hooks().  </dd> 
<dt><code>show</code> <code>cpusets</code></dt> 
<dd>Print numbered root and assigned CPU affinity sets. See <a href="/docs/linux/man/2-cpuset/">cpuset</a>(2) for more details.  </dd> 
<dt><code>show</code> <code>cyrixreg</code></dt> 
<dd>Show registers specific to the Cyrix processor.  </dd> 
<dt><code>show</code> <code>devmap</code></dt> 
<dd>Prints the contents of the static device mapping table. Currently only available on the ARM architecture.  </dd> 
<dt><code>show</code> <code>domain</code> <var>addr</var></dt> 
<dd>Print protocol domain structure <var>struct domain</var> at address <var>addr</var>. See the sys/domain.h header file for more details on the exact meaning of the structure fields.  </dd> 
<dt><code>show</code> <code>ffs</code> [<var>addr</var>]</dt> 
<dd>Show brief information about ffs mount at the address <var>addr</var>, if argument is given. Otherwise, provides the summary about each ffs mount.  </dd> 
<dt><code>show</code> <code>file</code> <var>addr</var></dt> 
<dd>Show information about the file structure <var>struct file</var> present at address <var>addr</var>.  </dd> 
<dt><code>show</code> <code>files</code></dt> 
<dd>Show information about every file structure in the system.  </dd> 
<dt><code>show</code> <code>freepages</code></dt> 
<dd>Show the number of physical pages in each of the free lists.  </dd> 
<dt><code>show</code> <code>geom</code> [<var>addr</var>]</dt> 
<dd>If the <var>addr</var> argument is not given, displays the entire GEOM topology. If <var>addr</var> is given, displays details about the given GEOM object (class, geom, provider or consumer).  </dd> 
<dt><code>show</code> <code>idt</code></dt> 
<dd>Show IDT layout. The first column specifies the IDT vector. The second one is the name of the interrupt/trap handler. Those functions are machine dependent.  </dd> 
<dt><code>show</code> <code>igi_list</code> <var>addr</var></dt> 
<dd>Show information about the IGMP structure <var>struct igmp_ifsoftc</var> present at <var>addr</var>.  </dd> 
<dt><code>show</code> <code>inodedeps</code> [<var>addr</var>]</dt> 
<dd>Show brief information about each inodedep structure. If <var>addr</var> is given, only inodedeps belonging to the fs located at the supplied address are shown.  </dd> 
<dt><code>show</code> <code>inpcb</code> <var>addr</var></dt> 
<dd>Show information on IP Control Block <var>struct in_pcb</var> present at <var>addr</var>.  </dd> 
<dt><code>show</code> <code>intr</code></dt> 
<dd>Dump information about interrupt handlers.  </dd> 
<dt><code>show</code> <code>intrcnt</code></dt> 
<dd>Dump the interrupt statistics.  </dd> 
<dt><code>show</code> <code>irqs</code></dt> 
<dd>Show interrupt lines and their respective kernel threads.  </dd> 
<dt><code>show</code> <code>jails</code></dt> 
<dd>Show the list of jail(8) instances. In addition to what jls(8) shows, also list kernel internal details.  </dd> 
<dt><code>show</code> <code>lapic</code></dt> 
<dd>Show information from the local APIC registers for this CPU.  </dd> 
<dt><code>show</code> <code>lock</code> <var>addr</var></dt> 
<dd>Show lock structure. The output format is as follows: <dl> 
<dt><code>class:</code></dt> 
<dd>Class of the lock. Possible types include mutex(9), rmlock(9), rwlock(9), sx(9).</dd> 
<dt><code>name:</code></dt> 
<dd>Name of the lock.</dd> 
<dt><code>flags:</code></dt> 
<dd>Flags passed to the lock initialization function. <i>flags</i> values are lock class specific.</dd> 
<dt><code>state:</code></dt> 
<dd>Current state of a lock. <i>state</i> values are lock class specific.</dd> 
<dt><code>owner:</code></dt> 
<dd>Lock owner.</dd> </dl>  </dd> 
<dt><code>show</code> <code>lockchain</code> <var>addr</var></dt> 
<dd>Show all threads a particular thread at address <var>addr</var> is waiting on based on non-spin locks.  </dd> 
<dt><code>show</code> <code>lockedbufs</code></dt> 
<dd>Show the same information as &quot;show buf&quot;, but for every locked <var>struct buf</var> object.  </dd> 
<dt><code>show</code> <code>lockedvnods</code></dt> 
<dd>List all locked vnodes in the system.  </dd> 
<dt><code>show</code> <code>locks</code></dt> 
<dd>Prints all locks that are currently acquired. This command is only available if witness(4) is included in the kernel.  </dd> 
<dt><code>show</code> <code>locktree</code></dt> 
 
<dt><code>show</code> <code>malloc</code></dt> 
<dd>Prints malloc(9) memory allocator statistics. The output format is as follows:  <dl> 
<dt><code>Type</code></dt> 
<dd>Specifies a type of memory. It is the same as a description string used while defining the given memory type with MALLOC_DECLARE(9).</dd> 
<dt><code>InUse</code></dt> 
<dd>Number of memory allocations of the given type, for which free(9) has not been called yet.</dd> 
<dt><code>MemUse</code></dt> 
<dd>Total memory consumed by the given allocation type.</dd> 
<dt><code>Requests</code></dt> 
<dd>Number of memory allocation requests for the given memory type.</dd> </dl> <p>The same information can be gathered in userspace with “<code>vmstat</code> <code>-m</code>”.</p>  </dd> 
<dt><code>show</code> <code>map</code>[<code>/</code><code>f</code>] <var>addr</var></dt> 
<dd>Prints the VM map at <var>addr</var>. If the <code>f</code> modifier is specified the complete map is printed.  </dd> 
<dt><code>show</code> <code>msgbuf</code></dt> 
<dd>Print the system's message buffer. It is the same output as in the “<code>dmesg</code>” case. It is useful if you got a kernel panic, attached a serial cable to the machine and want to get the boot messages from before the system hang.</dd> 
<dt><code>show</code> <code>mount</code></dt> 
<dd>Displays short info about all currently mounted file systems.  </dd> 
<dt><code>show</code> <code>mount</code> <var>addr</var></dt> 
<dd>Displays details about the given mount point.  </dd> 
<dt><code>show</code> <code>object</code>[<code>/</code><code>f</code>] <var>addr</var></dt> 
<dd>Prints the VM object at <var>addr</var>. If the <code>f</code> option is specified the complete object is printed.  </dd> 
<dt><code>show</code> <code>panic</code></dt> 
<dd>Print the panic message if set.  </dd> 
<dt><code>show</code> <code>page</code></dt> 
<dd>Show statistics on VM pages.  </dd> 
<dt><code>show</code> <code>pageq</code></dt> 
<dd>Show statistics on VM page queues.  </dd> 
<dt><code>show</code> <code>pciregs</code></dt> 
<dd>Print PCI bus registers. The same information can be gathered in userspace by running “<code>pciconf</code> <code>-lv</code>”.  </dd> 
<dt><code>show</code> <code>pcpu</code></dt> 
<dd>Print current processor state. The output format is as follows:  <dl> 
<dt><code>cpuid</code></dt> 
<dd>Processor identifier.</dd> 
<dt><code>curthread</code></dt> 
<dd>Thread pointer, process identifier and the name of the process.</dd> 
<dt><code>curpcb</code></dt> 
<dd>Control block pointer.</dd> 
<dt><code>fpcurthread</code></dt> 
<dd>FPU thread pointer.</dd> 
<dt><code>idlethread</code></dt> 
<dd>Idle thread pointer.</dd> 
<dt><code>APIC ID</code></dt> 
<dd>CPU identifier coming from APIC.</dd> 
<dt><code>currentldt</code></dt> 
<dd>LDT pointer.</dd> 
<dt><code>spin locks held</code></dt> 
<dd>Names of spin locks held.</dd> </dl>  </dd> 
<dt><code>show</code> <code>pgrpdump</code></dt> 
<dd>Dump process groups present within the system.  </dd> 
<dt><code>show</code> <code>proc</code> [<var>addr</var>]</dt> 
<dd>If no [<var>addr</var>] is specified, print information about the current process. Otherwise, show information about the process at address <var>addr</var>.  </dd> 
<dt><code>show</code> <code>procvm</code></dt> 
<dd>Show process virtual memory layout.  </dd> 
<dt><code>show</code> <code>protosw</code> <var>addr</var></dt> 
<dd>Print protocol switch structure <var>struct protosw</var> at address <var>addr</var>.  </dd> 
<dt><code>show</code> <code>registers</code>[<code>/</code><code>u</code>]</dt> 
<dd>Display the register set. If the <code>u</code> modifier is specified, it displays user registers instead of kernel registers or the currently saved one. <p><b>Warning</b>: The support of the <code>u</code> modifier depends on the machine. If not supported, incorrect information will be displayed.</p>  </dd> 
<dt><code>show</code> <code>rman</code> <var>addr</var></dt> 
<dd>Show resource manager object <var>struct rman</var> at address <var>addr</var>. Addresses of particular pointers can be gathered with &quot;show allrman&quot; command.  </dd> 
<dt><code>show</code> <code>rtc</code></dt> 
<dd>Show real time clock value. Useful for long debugging sessions.  </dd> 
<dt><code>show</code> <code>sleepchain</code></dt> 
<dd>Deprecated. Now an alias for <code>show</code> <code>lockchain</code>.  </dd> 
<dt><code>show</code> <code>sleepq</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>show</code> <code>sleepqueue</code></dt> 
<dd>Both commands provide the same functionality. They show sleepqueue <var>struct sleepqueue</var> structure. Sleepqueues are used within the FreeBSD kernel to implement sleepable synchronization primitives (thread holding a lock might sleep or be context switched), which at the time of writing are: condvar(9), sx(9) and standard msleep(9) interface.  </dd> 
<dt><code>show</code> <code>sockbuf</code> <var>addr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>show</code> <code>socket</code> <var>addr</var></dt> 
<dd>Those commands print <var>struct sockbuf</var> and <var>struct socket</var> objects placed at <var>addr</var>. Output consists of all values present in structures mentioned. For exact interpretation and more details, visit sys/socket.h header file.  </dd> 
<dt><code>show</code> <code>sysregs</code></dt> 
<dd>Show system registers (e.g., <code>cr0-4</code> on i386.) Not present on some platforms.  </dd> 
<dt><code>show</code> <code>tcpcb</code> <var>addr</var></dt> 
<dd>Print TCP control block <var>struct tcpcb</var> lying at address <var>addr</var>. For exact interpretation of output, visit netinet/tcp.h header file.  </dd> 
<dt><code>show</code> <code>thread</code> [<var>addr</var>]</dt> 
<dd>If no <var>addr</var> is specified, show detailed information about current thread. Otherwise, information about thread at <var>addr</var> is printed.  </dd> 
<dt><code>show</code> <code>threads</code></dt> 
<dd>Show all threads within the system. Output format is as follows:  <dl> 
<dt><code>First column</code></dt> 
<dd>Thread identifier (TID)</dd> 
<dt><code>Second column</code></dt> 
<dd>Thread structure address</dd> 
<dt><code>Third column</code></dt> 
<dd>Backtrace.</dd> </dl>  </dd> 
<dt><code>show</code> <code>tty</code> <var>addr</var></dt> 
<dd>Display the contents of a TTY structure in a readable form.  </dd> 
<dt><code>show</code> <code>turnstile</code> <var>addr</var></dt> 
<dd>Show turnstile <var>struct turnstile</var> structure at address <var>addr</var>. Turnstiles are structures used within the FreeBSD kernel to implement synchronization primitives which, while holding a specific type of lock, cannot sleep or context switch to another thread. Currently, those are: mutex(9), rwlock(9), rmlock(9).  </dd> 
<dt><code>show</code> <code>uma</code></dt> 
<dd>Show UMA allocator statistics. Output consists five columns:  <dl> 
<dt><code>Zone</code></dt> 
<dd>Name of the UMA zone. The same string that was passed to uma_zcreate(9) as a first argument.</dd> 
<dt><code>Size</code></dt> 
<dd>Size of a given memory object (slab).</dd> 
<dt><code>Used</code></dt> 
<dd>Number of slabs being currently used.</dd> 
<dt><code>Free</code></dt> 
<dd>Number of free slabs within the UMA zone.</dd> 
<dt><code>Requests</code></dt> 
<dd>Number of allocations requests to the given zone.</dd> </dl> <p>The very same information might be gathered in the userspace with the help of “<code>vmstat</code> <code>-z</code>”.</p>  </dd> 
<dt><code>show</code> <code>unpcb</code> <var>addr</var></dt> 
<dd>Shows UNIX domain socket private control block <var>struct unpcb</var> present at the address <var>addr</var>.  </dd> 
<dt><code>show</code> <code>vmochk</code></dt> 
<dd>Prints, whether the internal VM objects are in a map somewhere and none have zero ref counts.  </dd> 
<dt><code>show</code> <code>vmopag</code></dt> 
<dd>This is supposed to show physical addresses consumed by a VM object. Currently, it is not possible to use this command when witness(4) is compiled in the kernel.  </dd> 
<dt><code>show</code> <code>vnet</code> <var>addr</var></dt> 
<dd>Prints virtualized network stack <var>struct vnet</var> structure present at the address <var>addr</var>.  </dd> 
<dt><code>show</code> <code>vnode</code> [<var>addr</var>]</dt> 
<dd>Prints vnode <var>struct vnode</var> structure lying at [<var>addr</var>]. For the exact interpretation of the output, look at the sys/vnode.h header file.  </dd> 
<dt><code>show</code> <code>vnodebufs</code> <var>addr</var></dt> 
<dd>Shows clean/dirty buffer lists of the vnode located at <var>addr</var>.  </dd> 
<dt><code>show</code> <code>vpath</code> <var>addr</var></dt> 
<dd>Walk the namecache to lookup the pathname of the vnode located at <var>addr</var>.  </dd> 
<dt><code>show</code> <code>watches</code></dt> 
<dd>Displays all watchpoints. Shows watchpoints set with &quot;watch&quot; command.  </dd> 
<dt><code>show</code> <code>witness</code></dt> 
<dd>Shows information about lock acquisition coming from the witness(4) subsystem.  </dd> 
<dt><code>gdb</code></dt> 
<dd>Toggles between remote GDB and DDB mode. In remote GDB mode, another machine is required that runs <a href="/docs/linux/man/1-gdb/">gdb</a>(1) using the remote debug feature, with a connection to the serial console port on the target machine. Currently only available on the i386 architecture.  </dd> 
<dt><code>halt</code></dt> 
<dd>Halt the system.  </dd> 
<dt><code>kill</code> <var>sig pid</var></dt> 
<dd>Send signal <var>sig</var> to process <var>pid</var>. The signal is acted on upon returning from the debugger. This command can be used to kill a process causing resource contention in the case of a hung system. See <a href="/docs/linux/man/3-signal/">signal</a>(3) for a list of signals. Note that the arguments are reversed relative to <a href="/docs/linux/man/2-kill/">kill</a>(2).  </dd> 
<dt><code>reboot</code> [<var>seconds</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>reset</code> [<var>seconds</var>]</dt> 
<dd>Hard reset the system. If the optional argument <var>seconds</var> is given, the debugger will wait for this long, at most a week, before rebooting.  </dd> 
<dt><code>help</code></dt> 
<dd>Print a short summary of the available commands and command abbreviations.  </dd> 
<dt><code>capture on</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>capture off</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>capture reset</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>capture status</code></dt> 
<dd><code>ddb</code> supports a basic output capture facility, which can be used to retrieve the results of debugging commands from userspace using sysctl(3). <code>capture on</code> enables output capture; <code>capture off</code> disables capture. <code>capture reset</code> will clear the capture buffer and disable capture. <code>capture status</code> will report current buffer use, buffer size, and disposition of output capture. <p>Userspace processes may inspect and manage <code>ddb</code> capture state using <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8):</p> <p><code>debug.ddb.capture.bufsize</code> may be used to query or set the current capture buffer size.</p> <p><code>debug.ddb.capture.maxbufsize</code> may be used to query the compile-time limit on the capture buffer size.</p> <p><code>debug.ddb.capture.bytes</code> may be used to query the number of bytes of output currently in the capture buffer.</p> <p><code>debug.ddb.capture.data</code> returns the contents of the buffer as a string to an appropriately privileged process.</p> <p>This facility is particularly useful in concert with the scripting and textdump(4) facilities, allowing scripted debugging output to be captured and committed to disk as part of a textdump for later analysis. The contents of the capture buffer may also be inspected in a kernel core dump using kgdb(1).</p>  </dd> 
<dt><code>run</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>script</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>scripts</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>unscript</code></dt> 
<dd>Run, define, list, and delete scripts. See the SCRIPTING section for more information on the scripting facility.  </dd> 
<dt><code>textdump dump</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>textdump set</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>textdump status</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>textdump unset</code></dt> 
<dd>Use the <code>textdump dump</code> command to immediately perform a textdump. More information may be found in textdump(4). The <code>textdump set</code> command may be used to force the next kernel core dump to be a textdump rather than a traditional memory dump or minidump. <code>textdump status</code> reports whether a textdump has been scheduled. <code>textdump unset</code> cancels a request to perform a textdump as the next kernel core dump.</dd>
</dl> <h2>VARIABLES</h2>
<p>The debugger accesses registers and variables as <code>$</code><var>name</var>. Register names are as in the “<code>show</code> <code>registers</code>” command. Some variables are suffixed with numbers, and may have some modifier following a colon immediately after the variable name. For example, register variables can have a <code>u</code> modifier to indicate user register (e.g., “<code>$eax:u</code>”).</p>
<p>Built-in variables currently supported are:</p>

<dl> 
<dt><var>radix</var></dt> 
<dd>Input and output radix.</dd> 
<dt><var>maxoff</var></dt> 
<dd>Addresses are printed as “<var>symbol</var><code>+</code><var>offset</var>” unless <var>offset</var> is greater than <var>maxoff</var>.</dd> 
<dt><var>maxwidth</var></dt> 
<dd>The width of the displayed line.</dd> 
<dt><var>lines</var></dt> 
<dd>The number of lines. It is used by the built-in pager. Setting it to 0 disables paging.</dd> 
<dt><var>tabstops</var></dt> 
<dd>Tab stop width.</dd> 
<dt><var>work</var><var>xx</var></dt> 
<dd>Work variable; <var>xx</var> can take values from 0 to 31.</dd>
</dl> <h2>EXPRESSIONS</h2>
<p>Most expression operators in C are supported except ‘<code>~</code>’, ‘<code>^</code>’, and unary ‘<code>&amp;</code>’. Special rules in <code>ddb</code> are:</p>
<dl> 
<dt>Identifiers</dt> 
<dd>The name of a symbol is translated to the value of the symbol, which is the address of the corresponding object. ‘<code>.</code>’ and ‘<code>:</code>’ can be used in the identifier. If supported by an object format dependent routine, [<var>filename</var>:]<var>func</var>:<var>lineno</var>, [<var>filename</var>:]<var>variable</var>, and [<var>filename</var>:]<var>lineno</var> can be accepted as a symbol.</dd> 
<dt>Numbers</dt> 
<dd>Radix is determined by the first two letters: ‘<code>0x</code>’: hex, ‘<code>0o</code>’: octal, ‘<code>0t</code>’: decimal; otherwise, follow current radix.</dd> 
<dt><code>.</code></dt> 
<dd><var>dot</var></dd> 
<dt><code>+</code></dt> 
<dd><var>next</var></dd> 
<dt><code>..</code></dt> 
<dd>address of the start of the last line examined. Unlike <var>dot</var> or <var>next</var>, this is only changed by <code>examine</code> or <code>write</code> command.</dd> 
<dt><code>'</code></dt> 
<dd>last address explicitly specified.</dd> 
<dt><code>$</code><var>variable</var></dt> 
<dd>Translated to the value of the specified variable. It may be followed by a ‘<code>:</code>’ and modifiers as described above.</dd> 
<dt><var>a</var><code>#</code><var>b</var></dt> 
<dd>A binary operator which rounds up the left hand side to the next multiple of right hand side.</dd> 
<dt><code>*</code><var>expr</var></dt> 
<dd>Indirection. It may be followed by a ‘<code>:</code>’ and modifiers as described above.</dd>
</dl> <h2>SCRIPTING</h2>
<p><code>ddb</code> supports a basic scripting facility to allow automating tasks or responses to specific events. Each script consists of a list of DDB commands to be executed sequentially, and is assigned a unique name. Certain script names have special meaning, and will be automatically run on various <code>ddb</code> events if scripts by those names have been defined.</p>
<p>The <code>script</code> command may be used to define a script by name. Scripts consist of a series of <code>ddb</code> commands separated with the ‘<code>;</code>’ character. For example:</p> <pre>script kdb.enter.panic=bt; show pcpu
script lockinfo=show alllocks; show lockedvnods</pre> <p>The <code>scripts</code> command lists currently defined scripts.</p>
<p>The <code>run</code> command execute a script by name. For example:</p> <pre>run lockinfo</pre> <p>The <code>unscript</code> command may be used to delete a script by name. For example:</p> <pre>unscript kdb.enter.panic</pre> <p>These functions may also be performed from userspace using the ddb(8) command.</p>
<p>Certain scripts are run automatically, if defined, for specific <code>ddb</code> events. The follow scripts are run when various events occur:</p>
<dl> 
<dt><code>kdb.enter.acpi</code></dt> 
<dd>The kernel debugger was entered as a result of an acpi(4) event.</dd> 
<dt><code>kdb.enter.bootflags</code></dt> 
<dd>The kernel debugger was entered at boot as a result of the debugger boot flag being set.</dd> 
<dt><code>kdb.enter.break</code></dt> 
<dd>The kernel debugger was entered as a result of a serial or console break.</dd> 
<dt><code>kdb.enter.cam</code></dt> 
<dd>The kernel debugger was entered as a result of a CAM(4) event.</dd> 
<dt><code>kdb.enter.mac</code></dt> 
<dd>The kernel debugger was entered as a result of an assertion failure in the mac_test(4) module of the TrustedBSD MAC Framework.</dd> 
<dt><code>kdb.enter.ndis</code></dt> 
<dd>The kernel debugger was entered as a result of an ndis(4) breakpoint event.</dd> 
<dt><code>kdb.enter.netgraph</code></dt> 
<dd>The kernel debugger was entered as a result of a netgraph(4) event.</dd> 
<dt><code>kdb.enter.panic</code></dt> 
<dd>panic(9) was called.</dd> 
<dt><code>kdb.enter.powerfail</code></dt> 
<dd>The kernel debugger was entered as a result of a powerfail NMI on the sparc64 platform.</dd> 
<dt><code>kdb.enter.powerpc</code></dt> 
<dd>The kernel debugger was entered as a result of an unimplemented interrupt type on the powerpc platform.</dd> 
<dt><code>kdb.enter.sysctl</code></dt> 
<dd>The kernel debugger was entered as a result of the <code>debug.kdb.enter</code> sysctl being set.</dd> 
<dt><code>kdb.enter.trapsig</code></dt> 
<dd>The kernel debugger was entered as a result of a trapsig event on the sparc64 platform.</dd> 
<dt><code>kdb.enter.unionfs</code></dt> 
<dd>The kernel debugger was entered as a result of an assertion failure in the union file system.</dd> 
<dt><code>kdb.enter.unknown</code></dt> 
<dd>The kernel debugger was entered, but no reason has been set.</dd> 
<dt><code>kdb.enter.vfslock</code></dt> 
<dd>The kernel debugger was entered as a result of a VFS lock violation.</dd> 
<dt><code>kdb.enter.watchdog</code></dt> 
<dd>The kernel debugger was entered as a result of a watchdog firing.</dd> 
<dt><code>kdb.enter.witness</code></dt> 
<dd>The kernel debugger was entered as a result of a witness(4) violation.</dd>
</dl>
<p>In the event that none of these scripts is found, <code>ddb</code> will attempt to execute a default script:</p>
<dl> 
<dt><code>kdb.enter.default</code></dt> 
<dd>The kernel debugger was entered, but a script exactly matching the reason for entering was not defined. This can be used as a catch-all to handle cases not specifically of interest; for example, <code>kdb.enter.witness</code> might be defined to have special handling, and <code>kdb.enter.default</code> might be defined to simply panic and reboot.</dd>
</dl> <h2>HINTS</h2>
<p>On machines with an ISA expansion bus, a simple NMI generation card can be constructed by connecting a push button between the A01 and B01 (CHCHK# and GND) card fingers. Momentarily shorting these two fingers together may cause the bridge chipset to generate an NMI, which causes the kernel to pass control to <code>ddb</code>. Some bridge chipsets do not generate a NMI on CHCHK#, so your mileage may vary. The NMI allows one to break into the debugger on a wedged machine to diagnose problems. Other bus' bridge chipsets may be able to generate NMI using bus specific methods. There are many PCI and PCIe add-in cards which can generate NMI for debugging. Modern server systems typically use IPMI to generate signals to enter the debugger. The <code>devel/ipmitool</code> port can be used to send the <code>chassis power diag</code> command which delivers an NMI to the processor. Embedded systems often use JTAG for debugging, but rarely use it in combination with <code>ddb</code>.</p>
<p>For serial consoles, you can enter the debugger by sending a BREAK condition on the serial line if <code>options BREAK_TO_DEBUGGER</code> is specified in the kernel. Most terminal emulation programs can send a break sequence with a special key sequence or via a menu item. However, in some setups, sending the break can be difficult to arrange or happens spuriously, so if the kernel contains <code>options ALT_BREAK_TO_DEBUGGER</code> then the sequence of CR TILDE CTRL-B enters the debugger; CR TILDE CTRL-P causes a panic instead of entering the debugger; and CR TILDE CTRL-R causes an immediate reboot. In all the above sequences, CR is a Carriage Return and is usually sent by hitting the Enter or Return key. TILDE is the ASCII tilde character (~). CTRL-x is Control x created by hitting the control key and then x and then releasing both.</p>
<p>The break to enter the debugger behavior may be enabled at run-time by setting the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) <code>debug.kdb.break_to_debugger</code> to 1. The alternate sequence to enter the debugger behavior may be enabled at run-time by setting the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) <code>debug.kdb.alt_break_to_debugger</code> to 1. The debugger may be entered by setting the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) <code>debug.kdb.enter</code> to 1.</p> <h2>FILES</h2>
<p>Header files mentioned in this manual page can be found below /usr/include directory.</p>

<ul> <li>sys/buf.h</li> <li>sys/domain.h</li> <li>netinet/in_pcb.h</li> <li>sys/socket.h</li> <li>sys/vnode.h</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gdb/">gdb</a>(1), kgdb(1), acpi(4), CAM(4), mac_test(4), ndis(4), netgraph(4), textdump(4), witness(4), ddb(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), panic(9)</p> <h2>HISTORY</h2>
<p>The <code>ddb</code> debugger was developed for Mach, and ported to 386BSD-0.1. This manual page translated from <a href="/docs/linux/man/7-man/">man</a>(7) macros by Garrett Wollman.</p>
<p>Robert N. M. Watson added support for <code>ddb</code> output capture, textdump(4) and scripting in FreeBSD 7.1.</p>
