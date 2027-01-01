---
title: "avr-run(1)"
name: "avr-run"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avr-run/"
description: "simulator – GNU simulator for AVR"
---

<p>simulator – GNU simulator for AVR</p> <h2>SYNOPSIS</h2>
<pre><code>avr-run [options] [VAR=VAL|--] program [program args]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-t[on</b>|off], <b>--trace[</b>=<i>on</i>|off]</dt> 
<dd>Trace useful things</dd> 
<dt><b>--trace-insn[</b>=<i>on</i>|off]</dt> 
<dd>Perform instruction tracing</dd> 
<dt><b>--trace-disasm[</b>=<i>on</i>|off]</dt> 
<dd>Disassemble instructions (slower, but more accurate)</dd> 
<dt><b>--trace-decode[</b>=<i>on</i>|off]</dt> 
<dd>Trace instruction decoding</dd> 
<dt><b>--trace-extract[</b>=<i>on</i>|off]</dt> 
<dd>Trace instruction extraction</dd> 
<dt><b>--trace-linenum[</b>=<i>on</i>|off]</dt> 
<dd>Perform line number tracing (implies <b>--trace-insn</b>)</dd> 
<dt><b>--trace-memory[</b>=<i>on</i>|off]</dt> 
<dd>Trace memory operations</dd> 
<dt><b>--trace-alu[</b>=<i>on</i>|off]</dt> 
<dd>Trace ALU (Arithmetic Logic Unit) operations</dd> 
<dt><b>--trace-fpu[</b>=<i>on</i>|off]</dt> 
<dd>Trace FPU (Floating Point Unit) operations</dd> 
<dt><b>--trace-vpu[</b>=<i>on</i>|off]</dt> 
<dd>Trace VPU (Vector Processing Unit) operations</dd> 
<dt><b>--trace-branch[</b>=<i>on</i>|off]</dt> 
<dd>Trace branching</dd> 
<dt><b>--trace-semantics[</b>=<i>on</i>|off]</dt> 
<dd>Perform ALU, FPU, VPU, MEMORY, and BRANCH tracing</dd> 
<dt><b>--trace-model[</b>=<i>on</i>|off]</dt> 
<dd>Include model performance data</dd> 
<dt><b>--trace-core[</b>=<i>on</i>|off]</dt> 
<dd>Trace core operations</dd> 
<dt><b>--trace-events[</b>=<i>on</i>|off]</dt> 
<dd>Trace events</dd> 
<dt><b>--trace-syscall[</b>=<i>on</i>|off]</dt> 
<dd>Trace system calls</dd> 
<dt><b>--trace-register[</b>=<i>on</i>|off]</dt> 
<dd>Trace cpu register accesses</dd> 
<dt><b>--trace-debug[</b>=<i>on</i>|off]</dt> 
<dd>Add information useful for debugging the simulator to the tracing output</dd> 
<dt><b>--trace-file</b> FILE NAME</dt> 
<dd>Specify tracing output file</dd> 
<dt><b>-p[on</b>|off], <b>--profile[</b>=<i>on</i>|off]</dt> 
<dd>Perform profiling</dd> 
<dt><b>--profile-insn[</b>=<i>on</i>|off]</dt> 
<dd>Perform instruction profiling</dd> 
<dt><b>--profile-memory[</b>=<i>on</i>|off]</dt> 
<dd>Perform memory profiling</dd> 
<dt><b>--profile-core[</b>=<i>on</i>|off]</dt> 
<dd>Perform CORE profiling</dd> 
<dt><b>--profile-model[</b>=<i>on</i>|off]</dt> 
<dd>Perform model profiling</dd> 
<dt><b>--profile-cpu-frequency</b> CPU FREQUENCY</dt> 
<dd>Specify the speed of the simulated cpu clock</dd> 
<dt><b>--profile-file</b> FILE NAME</dt> 
<dd>Specify profile output file</dd> 
<dt><b>--profile-pc[</b>=<i>on</i>|off]</dt> 
<dd>Perform PC profiling</dd> 
<dt><b>-F</b> PC PROFILE FREQUENCY, <b>--profile-pc-frequency</b> PC PROFILE FREQUENCY</dt> 
<dd>Specified PC profiling frequency</dd> 
<dt><b>-S</b> PC PROFILE SIZE, <b>--profile-pc-size</b> PC PROFILE SIZE</dt> 
<dd>Specify PC profiling size</dd> 
<dt><b>--profile-pc-granularity</b> PC PROFILE GRANULARITY</dt> 
<dd>Specify PC profiling sample coverage</dd> 
<dt><b>--profile-pc-range</b> BASE,BOUND</dt> 
<dd>Specify PC profiling address range</dd> 
<dt><b>--hw-info</b>, <b>--info-hw</b></dt> 
<dd>List configurable hw regions</dd> 
<dt><b>--hw-trace[</b>=<i>on</i>|off], <b>--trace-hw</b></dt> 
<dd>Trace all hardware devices</dd> 
<dt><b>--hw-device</b> DEVICE</dt> 
<dd>Add the specified device</dd> 
<dt><b>--hw-list</b></dt> 
<dd>List the device tree</dd> 
<dt><b>--hw-file</b> FILE</dt> 
<dd>Add the devices listed in the file</dd> 
<dt><b>--sockser-addr</b> SOCKET ADDRESS</dt> 
<dd>Set serial emulation socket address</dd> 
<dt><b>--watch-cycles-ACTION</b> [+]COUNT</dt> 
<dd>Watch the simulator, take ACTION in COUNT cycles (`+' for every COUNT cycles), ACTION is int breakpoint</dd> 
<dt><b>--watch-pc-ACTION</b> [!]ADDRESS</dt> 
<dd>Watch the PC, take ACTION when matches ADDRESS (in range ADDRESS,ADDRESS), `!' negates test</dd> 
<dt><b>--watch-clock-ACTION</b> [+]MILLISECONDS</dt> 
<dd>Watch the clock, take ACTION after MILLISECONDS (`+' for every MILLISECONDS)</dd> 
<dt><b>--watch-delete</b> IDENT|all|pc|cycles|clock</dt> 
<dd>Delete a watchpoint</dd> 
<dt><b>--watch-info</b></dt> 
<dd>List scheduled watchpoints</dd> 
<dt><b>--memory-delete</b> ADDRESS|all, <b>--delete-memory</b> ADDRESS</dt> 
<dd>Delete memory at ADDRESS (all addresses)</dd> 
<dt><b>--memory-region</b> ADDRESS,SIZE[,MODULO]</dt> 
<dd>Add a memory region</dd> 
<dt><b>--memory-alias</b> ADDRESS,SIZE{,ADDRESS}</dt> 
<dd>Add memory shadow</dd> 
<dt><b>--memory-size</b> &lt;size&gt;[in bytes, Kb (k suffix), Mb (m suffix) or Gb (g suffix)]</dt> 
<dd>Add memory at address zero</dd> 
<dt><b>--memory-fill</b> VALUE</dt> 
<dd>Fill subsequently added memory regions</dd> 
<dt><b>--memory-clear</b></dt> 
<dd>Clear subsequently added memory regions</dd> 
<dt><b>--memory-mapfile</b> FILE</dt> 
<dd>Memory-map next memory region from file</dd> 
<dt><b>--memory-info</b>, <b>--info-memory</b></dt> 
<dd>List configurable memory regions</dd> 
<dt><b>--map-info</b></dt> 
<dd>List mapped regions</dd> 
<dt><b>--model</b> MODEL</dt> 
<dd>Specify model to simulate</dd> 
<dt><b>--model-info</b>, <b>--info-model</b></dt> 
<dd>List selectable models</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output</dd> 
<dt><b>-E</b> B|big|L|little, <b>--endian</b> B|big|L|little</dt> 
<dd>Set endianness</dd> 
<dt><b>--environment</b> user|virtual|operating</dt> 
<dd>Set running environment</dd> 
<dt><b>--alignment</b> strict|nonstrict|forced</dt> 
<dd>Set memory access alignment</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Print debugging messages</dd> 
<dt><b>--debug-insn</b></dt> 
<dd>Print instruction debugging messages</dd> 
<dt><b>--debug-file</b> FILE NAME</dt> 
<dd>Specify debugging output file</dd>
</dl>
<p><b>--do-command</b> COMMAND</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help information</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information</dd> 
<dt><b>--architecture</b> MACHINE</dt> 
<dd>Specify the architecture to use</dd> 
<dt><b>--architecture-info</b>, <b>--info-architecture</b></dt> 
<dd>List supported architectures</dd> 
<dt><b>--target</b> BFDNAME</dt> 
<dd>Specify the object-code format for the object files</dd> 
<dt><b>--target-info</b>, <b>--info-target</b></dt> 
<dd>List supported targets</dd> 
<dt><b>--load-</b>{lma,vma}</dt> 
<dd>Use VMA or LMA addresses when loading image (default LMA)</dd> 
<dt><b>--sysroot</b> SYSROOT</dt> 
<dd>Root for system calls with absolute file-names and cwd at start</dd> 
<dt><b>--argv0</b> ARGV0</dt> 
<dd>Set argv[0] to the specified string</dd> 
<dt><b>--env-set</b> VAR=VAL</dt> 
<dd>Set the variable in the program's environment</dd> 
<dt><b>--env-unset</b> VAR</dt> 
<dd>Unset the variable in the program's environment</dd> 
<dt><b>--env-clear</b></dt> 
<dd>Clear the program's environment</dd>
</dl>
<p>Note: Depending on the simulator configuration some options</p>
<dl> 
 
<dd>may not be applicable</dd>
</dl>
<p>VAR=VAL Environment variables to set. Ignored if <b>--</b> is used. program args Arguments to pass to simulated program.</p>
<dl> 
 
<dd>Note: Very few simulators support this.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>simulator</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>simulator</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info simulator</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
