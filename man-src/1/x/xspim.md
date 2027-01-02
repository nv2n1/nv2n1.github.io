---
title: "xspim(1)"
name: "xspim"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xspim/"
description: "xspim – A MIPS32 Simulator"
---

<p>xspim – A MIPS32 Simulator</p>
 <h2>SYNTAX</h2>
<p><b>xspim</b> [<i>-asm/-bare</i> 	<i>-exception/-noexception</i> <i>-quiet/-noquiet</i> 	<i>-mapped_io/-nomapped_io</i> <br/> <i>-delayed_branches</i> 	<i>-delayed_loads</i> <br/> <i>-stext size</i> 	<i>-sdata size</i> 	<i>-sstack size</i> 	<i>-sktext size</i> 	<i>-skdata size</i> 	<i>-ldata size</i> 	<i>-lstack size</i> <i>-lkdata size</i> <br/> <i>-hexgpr/-nohexgpr</i> 	<i>-hexfpr/-nohexfpr</i>] <br/> <i>-file file</i> <i>-execute file</i></p>
 <h2>DESCRIPTION</h2>
<p>SPIM S20 is a simulator that runs programs for the MIPS32 RISC computers. SPIM can read and immediately execute files containing assembly language or MIPS executable files. SPIM is a self-contained system for running these programs and contains a debugger and interface to a few operating system services.</p>
<p>SPIM comes in two versions. The plain version is called <i>spim</i>. It runs on any type of terminal. It operates like most programs of this type: you type a line of text, hit the <i>return</i> key, and <i>spim</i> executes your command. The fancier version of SPIM is called <i>xspim</i>. It uses the X-window system, so you must have a bit-mapped display to run it. <i>xspim</i>, however, is a much easier program to learn and use because its commands are always visible on the screen and because it continually displays the machine's registers.</p>
 <h2>OPTIONS</h2>
<p><i>xspim</i> has many options:</p>

<dl> 
<dt><b>-asm</b></dt> 
<dd>Simulate the virtual MIPS machine provided by the assembler. This is the default.  </dd> 
<dt><b>-bare</b></dt> 
<dd>Simulate a bare MIPS machine without pseudo-instructions or the additional addressing modes provided by the assembler. Implies <i>-quiet</i>.  </dd> 
<dt><b>-exception</b></dt> 
<dd>Load the standard exception handler and startup code. This is the default.  </dd> 
<dt><b>-noexception</b></dt> 
<dd>Do not load the standard exception handler and startup code. This exception handler handles exceptions. When an exception occurs, SPIM jumps to location 0x80000080, which must contain code to service the exception. In addition, this file contains startup code that invokes the routine <i>main</i>. Without the startup routine, SPIM begins execution at the instruction labeled <i>__start</i>.  </dd> 
<dt><b>-quiet</b></dt> 
<dd>Print a message when an exception occurs. This is the default.  </dd> 
<dt><b>-noquiet</b></dt> 
<dd>Do not print a message at exceptions.  </dd> 
<dt><b>-mapped_io</b></dt> 
<dd>Enable the memory-mapped IO facility. Programs that use SPIM syscalls to read from the terminal <b>cannot</b> also use memory-mapped IO.  </dd> 
<dt><b>-nomapped_io</b></dt> 
<dd>Disable the memory-mapped IO facility.  </dd> 
<dt><b>-delayed_branches</b></dt> 
<dd>Simulate MIPS's delayed control transfers by executing the instruction after a branch, jump, or call before transferring control. SPIM's default is to simulate non-delayed transfers, unless the -bare flag is set.  </dd> 
<dt><b>-delayed_loads</b></dt> 
<dd>Simulate MIPS's original, non-interlocked load instructions. SPIM's default is to simulate non-delayed loads, unless the -bare flag is set.  </dd> 
<dt><b>-stext size</b> <b>-sdata size</b> <b>-sstack size</b> <b>-sktext size</b> <b>-skdata size</b></dt> 
<dd>Sets the initial size of memory segment <b>seg</b> to be <i>size</i> bytes. The memory segments are named: <i>text</i>, <i>data</i>, <i>stack</i>, <i>ktext</i>, and <i>kdata</i>. The <i>text</i> segment contains instructions from a program. The <i>data</i> segment holds the program's data. The <i>stack</i> segment holds its runtime stack. In addition to running a program, SPIM also executes system code that handles interrupts and exceptions. This code resides in a separate part of the address space called the <i>kernel</i>. The <i>ktext</i> segment holds this code's instructions and <i>kdata</i> holds its data. There is no <i>kstack</i> segment since the system code uses the same stack as the program. For example, the pair of arguments <i>-sdata</i> <i>2000000</i> starts the user data segment at 2,000,000 bytes.  </dd> 
<dt><b>-ldata size</b> <b>-lstack size</b> <b>-lkdata size</b></dt> 
<dd>Sets the limit on how large memory segment <i>seg</i> can grow to be <i>size</i> bytes. The memory segments that can grow are <i>data</i>, <i>stack</i>, and <i>kdata</i>.  </dd> 
<dt><b>-hexgpr</b></dt> 
<dd>Disply the general purpose registers (GPRs) in hexadecimal.  </dd> 
<dt><b>-nohexgpr</b></dt> 
<dd>Disply the general purpose registers (GPRs) in decimal.  </dd> 
<dt><b>-hexfpr</b></dt> 
<dd>Disply the floating-point registers (FPRs) in hexadecimal.  </dd> 
<dt><b>-nohexfpr</b></dt> 
<dd>Disply the floating-point registers (FPRs) as floating-point values  </dd> 
<dt><b>-file file</b> 10</dt> 
<dd>Load and execute the assembly code in the file.  </dd> 
<dt><b>-execute file</b> 10</dt> 
<dd>Load and execute the MIPS <i>executable</i> (a.out) file. Only works on systems using a MIPS processors.  </dd>
</dl> <h2>BUGS</h2>
<p>Instruction opcodes cannot be used as labels.</p>
 <h2>SEE ALSO</h2>
<p>spim(1) <br/> James R. Larus, ``SPIM S20: A MIPS R2000 Simulator,'' included with SPIM distribution.</p>
 <h2>AUTHOR</h2>
<p>James R. Larus, Computer Sciences Department, University of Wisconsin-Madison. Current address: James R Larus (larus@microsoft.com), Microsoft Research.</p>
