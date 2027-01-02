---
title: "esil(7)"
name: "esil"
section: "7"
letter: "e"
url: "/docs/linux/man/7-esil/"
description: "ESIL – Evaluable Strings Intermediate Language"
---

<p><code>ESIL</code> – Evaluable Strings Intermediate Language</p> <h2>SYNOPSIS</h2>
<p>ESIL (Evaluable Strings Intermediate Language) provides an abstract, stack-based format for representing CPU instruction semantics across various architectures, facilitating instruction emulation for analysis and debugging within the radare2 framework.</p><h2>DESCRIPTION</h2>
<p>Evaluable Strings Intermediate Language (ESIL) adopts a Forth-like syntax, offering a method to describe and emulate the behavior of machine instructions in a platform-agnostic manner. It is particularly useful in reverse engineering, allowing for cross-architecture binary analysis and exploitation through radare2.</p>
<p>At its core, ESIL is a stack-based language where operations manipulate values on a stack. Each CPU instruction gets translated into an ESIL expression that models its behavior. This abstraction layer allows radare2 to emulate code execution without actually running it, making it invaluable for analyzing untrusted binaries or understanding complex code flows.</p> <h2>SYNTAX</h2>
<p>ESIL expressions use a series of operands and operations, manipulating values on an internal stack. These expressions are executed within an ESIL virtual machine (VM), enabling the simulation of CPU instructions' effects on registers and memory.</p>
<p>The basic components of ESIL syntax are:</p>

<ul> <li>Uppercase words are special keywords that operate on the ESIL VM (e.g., POP, DUP, TRAP)</li> <li>Lowercase words are register names that can be used for reading or writing through operations</li> <li>Words starting with $ represent internal variables of the VM that are readonly (e.g., $z for zero flag)</li> <li>Numbers can be in base 10 or hexadecimal (with 0x prefix)</li> <li>Operations are separated by commas</li> <li>Results are pushed onto the stack or written to registers/memory</li>
</ul>
<p>The rest of keywords can be added or removed via ESIL or architecture plugins, but this document describes the common and standard ESIL commands.</p> <h2>USING ESIL IN RADARE2</h2>
<p>Radare2 provides several ways to work with ESIL:</p>

<ul> <li>The 'e asm.esil=true' option displays ESIL expressions alongside assembly instructions</li> <li>The 'e emu.str=true' option enables string emulation during analysis</li> <li>The 'ae' command family provides ways to evaluate and debug ESIL expressions</li> <li>Visual mode offers ESIL debugging capabilities through VdE command</li>
</ul>
<p>These features allow users to inspect register states, memory modifications, and operation flow without actually executing the binary code on the CPU.</p> <h2>ESIL COMMANDS</h2>
<p>Radare2 leverages ESIL for detailed emulation of instruction execution, enabling users to step through instructions, inspect changes to registers and memory, and evaluate conditional logic in a controlled environment.</p>
<p>Here are the most commonly used ESIL-related commands:</p>
<dl> 
<dt><code>ae</code> <var>[expr]</var></dt> 
<dd>Evaluate an ESIL expression. Note that some expressions contain special characters that can be evaluated by the radare2 shell, so it's better to prefix the command with a single quote ' to skip that parsing.</dd> 
<dt><code>aei</code></dt> 
<dd>Initialize the ESIL VM state (required before emulation)</dd> 
<dt><code>aeim</code></dt> 
<dd>Initialize ESIL VM stack memory</dd> 
<dt><code>aeip</code></dt> 
<dd>Initialize ESIL program counter to current offset</dd> 
<dt><code>aer</code></dt> 
<dd>Show or modify ESIL registers</dd> 
<dt><code>aes</code></dt> 
<dd>ESIL Step: execute a single step in ESIL emulation</dd> 
<dt><code>aeso</code></dt> 
<dd>ESIL Step Over: perform a step over call instructions in ESIL emulation</dd> 
<dt><code>aesu</code> <var>[addr]</var></dt> 
<dd>ESIL Step Until: continue ESIL execution until a specified address is reached</dd> 
<dt><code>aev</code> <var>[expr]</var></dt> 
<dd>Enter the interactive visual debugger to debug and emulate an ESIL expression</dd>
</dl>
<p>Typical workflow for ESIL emulation:</p> <pre>aei      # Initialize ESIL VM state
aeim     # Initialize memory for ESIL VM
aeip     # Set program counter to current address
aes      # Start stepping through instructions</pre> <h2>ESIL OPERATION CATEGORIES</h2>
<p>The comma-separated words in an ESIL expression can be grouped into different categories:</p>
<dl> 
<dt><code>Internal flags</code></dt> 
<dd>Prefixed with '$', they represent internal states of the ESIL VM and are used to perform conditional operations:  <ul> <li>$z - Zero flag: Set when result is zero</li> <li>$c - Carry flag: Set when operation produces a carry</li> <li>$b - Borrow flag: Set when operation requires a borrow</li> <li>$p - Parity flag: Set when result has even parity</li> <li>$s - Sign flag: Set when result is negative</li> <li>$o - Overflow flag: Set when result overflows</li> <li>$$ - Current address being executed</li> <li>$ds, $jt, $js - Used for delay slots and jump targeting</li> </ul> </dd> 
<dt><code>Assignment operations</code></dt> 
<dd>Pop value and destination from stack and perform assignment:  <ul> <li>= : Strong assignment (updates flags)</li> <li>:= : Weak assignment (no flag updates)</li> </ul> </dd> 
<dt><code>Arithmetic and binary operations</code></dt> 
<dd>Basic math operations:  <ul> <li>+ - Addition</li> <li>- - Subtraction</li> <li>* - Multiplication</li> <li>L* - Long multiplication (128-bit result)</li> <li>/ - Division</li> <li>~/ - Signed division</li> <li>% - Modulo</li> <li>~% - Signed modulo</li> <li>~ - Sign extension</li> <li>&amp; - Bitwise AND</li> <li>| - Bitwise OR</li> <li>^ - Bitwise XOR</li> <li>! - Logical NOT</li> <li>&lt;&lt; - Left shift</li> <li>&gt;&gt; - Right shift</li> <li>ROL - Rotate left</li> <li>ROR - Rotate right</li> <li>ASR - Arithmetic shift right</li> </ul> </dd> 
<dt><code>Comparison operations</code></dt> 
<dd>Compare values and set flags:  <ul> <li>== - Equality comparison</li> <li>&lt; - Less than</li> <li>&lt;= - Less than or equal</li> <li>&gt; - Greater than</li> <li>&gt;= - Greater than or equal</li> </ul> </dd> 
<dt><code>Control flow</code></dt> 
<dd>Conditional expressions and flow control:  <ul> <li>?{ - If condition, execute next block if top of stack is non-zero</li> <li>} - End of conditional block</li> <li>}{ - Else statement</li> <li>GOTO - Jump to specified location</li> <li>BREAK - Stop execution</li> </ul> </dd> 
<dt><code>Memory access</code></dt> 
<dd>Read from or write to memory:  <ul> <li>Reading: [1], [2], [4], [8], [16] - Read 1, 2, 4, 8, or 16 bytes</li> <li>Writing: =[1], =[2], =[4], =[8], =[16] - Write 1, 2, 4, 8, or 16 bytes</li> <li>Combined: |=[2], +=[4], &amp;=[4], --=[2] - Read-modify-write operations</li> <li>Special: [*], =[*] - Variable size operations</li> </ul> </dd> 
<dt><code>Stack manipulation</code></dt> 
<dd>Special operations to manage the ESIL stack:  <ul> <li>STACK - Display stack contents</li> <li>POP - Remove top value</li> <li>DUP - Duplicate top value</li> <li>NUM - Push number or register value</li> <li>SWAP - Swap top two values</li> <li>CLEAR - Empty the stack</li> </ul> </dd> 
<dt><code>Special operations</code></dt> 
<dd>  <ul> <li>() - Syscall</li> <li>$ - Hardware interrupt</li> <li>#! - Execute radare2 command</li> <li>TRAP - CPU trap</li> <li>BITS - Change bits mode</li> </ul> </dd> 
<dt><code>Floating point operations</code></dt> 
<dd>  <ul> <li>NAN - Check if value is Not-a-Number</li> <li>I2D, U2D - Convert integer to double (signed, unsigned)</li> <li>D2I - Convert double to integer</li> <li>D2F, F2D - Convert between double and float</li> <li>F==, F!=, F&lt;, F&lt;= - Floating point comparisons</li> <li>F+, F-, F*, F/ - Floating point arithmetic</li> <li>-F - Negate floating point value</li> <li>CEIL, FLOOR, ROUND - Rounding operations</li> <li>SQRT - Square root</li> </ul> </dd>
</dl> <h2>UNDERSTANDING ESIL EXPRESSIONS</h2>
<p>ESIL expressions are evaluated from left to right, with values being pushed onto or popped from a stack. The following examples demonstrate how common CPU instructions translate to ESIL:</p>
<dl> 
<dt><code>mov eax, 0x3</code></dt> 
<dd>Simply assigns the value 3 to register eax: <pre>3,eax,=</pre> </dd> 
<dt><code>add ebx, eax</code></dt> 
<dd>Adds the value in eax to ebx and stores the result in ebx: <pre>eax,ebx,+=</pre> This is equivalent to the longer form: <pre>eax,ebx,+,ebx,=</pre> </dd> 
<dt><code>xor eax, eax</code></dt> 
<dd>Performs XOR on eax with itself (effectively zeroing it): <pre>eax,eax,^=</pre> </dd> 
<dt><code>mov byte [ebx], 0x3</code></dt> 
<dd>Writes the value 3 to the memory address in ebx: <pre>3,ebx,=[1]</pre> </dd> 
<dt><code>test eax, eax</code></dt> 
<dd>Sets flags based on eax value (primarily the zero flag): <pre>eax,eax,&amp;,zf,=</pre> </dd> 
<dt><code>jz 0x123456</code></dt> 
<dd>Jumps to address if zero flag is set: <pre>zf,?{,0x123456,eip,=,}</pre> </dd>
</dl> <h2>VISUAL ESIL DEBUGGER</h2>
<p>Radare2 provides a visual ESIL debugger that allows stepping through ESIL expressions to understand exactly how they work. This is accessed through the 'aev' command or in visual mode with 'VdE'.</p>
<p>The visual ESIL debugger offers several advantages:</p>

<ul> <li>Step-by-step execution of ESIL expressions</li> <li>Visualization of the stack after each operation</li> <li>Inspection of register and flag changes</li> <li>Memory access monitoring</li> <li>Finer-grained control than regular ESIL emulation</li>
</ul>
<p>When using the visual ESIL debugger, you can use the following controls:</p>
<dl> 
<dt><code>s</code></dt> 
<dd>Step forward one ESIL operation</dd> 
<dt><code>r</code></dt> 
<dd>Reset the ESIL VM state</dd> 
<dt><code>q</code></dt> 
<dd>Quit the debugger</dd>
</dl>
<p>This tool is particularly useful for understanding complex instructions or when debugging emulation issues.</p> <h2>PRACTICAL USAGE EXAMPLES</h2>
<p>Here are some practical ways to use ESIL in radare2 for analysis and debugging:</p>
<dl> 
<dt><code>Basic ESIL evaluation</code></dt> 
<dd>To evaluate a simple ESIL expression: <pre>[0x00000000]&gt; ae 1,1,+
2</pre> </dd> 
<dt><code>Step-by-step emulation</code></dt> 
<dd>To emulate a function and see register changes: <pre>[0x00000000]&gt; aei      # Initialize ESIL VM
[0x00000000]&gt; aeim     # Initialize memory
[0x00000000]&gt; aeip     # Set PC to current address
[0x00000000]&gt; aes      # Step one instruction
[0x00000000]&gt; aer      # View registers</pre> </dd> 
<dt><code>ESIL debugging of an expression</code></dt> 
<dd>To debug a complex ESIL expression using the visual debugger: <pre>[0x00000000]&gt; aev 1,5,+,eax,=</pre> </dd> 
<dt><code>Conditional emulation</code></dt> 
<dd>To emulate until a condition is met: <pre>[0x00000000]&gt; aecu 0x4000  # Continue until address 0x4000</pre> </dd>
</dl> <h2>R2WARS</h2>
<p>A code-wars like game implemented on top of ESIL used in the r2con conference. Players write small programs that compete in a virtual arena, with the ESIL VM executing and evaluating their behavior.</p>
<p>More information: https://github.com/radareorg/r2wars</p> <h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>WWW</h2>
<p>https://www.radare.org/</p> <h2>AUTHORS</h2>
<p>pancake &lt;pancake@nopcode.org&gt;</p>
