---
title: "rasm2(1)"
name: "rasm2"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rasm2/"
description: "rasm2 – Radare2 Assembler and Disassembler Tool"
---

<p><code>rasm2</code> – Radare2 Assembler and Disassembler Tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rasm2</code></td> <td>[<code>-ACdDehHjLvwrNqxp</code>] [<code>-a</code> <var>arch</var>] [<code>-b</code> <var>bits</var>] [<code>-c</code> <var>cpu</var>] [<code>-F</code> <var>parser</var>] [<code>-k</code> <var>kernel</var>] [<code>-o</code> <var>ofile</var>] [<code>-s</code> <var>addr</var>] [<code>-@</code> <var>addr</var>] [<code>-S</code> <var>syntax</var>] [<code>-i</code> <var>len</var>] [<code>-l</code> <var>len</var>] [<var>code|hex|-</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Assembles and disassembles code or hexpair strings for multiple architectures and syntax formats.</p>
<dl> 
<dt><code>-a</code> <var>arch</var></dt> 
<dd>Set architecture plugin</dd> 
<dt><code>-A</code></dt> 
<dd>Show analysis information of given hexpair string</dd> 
<dt><code>-b</code> <var>bits</var></dt> 
<dd>Set architecture bits (8, 16, 32, 64)</dd> 
<dt><code>-B</code></dt> 
<dd>Binary input/output (-l is mandatory for binary input)</dd> 
<dt><code>-c</code> <var>cpu</var></dt> 
<dd>Select specific CPU (depends on -a arch)</dd> 
<dt><code>-C</code></dt> 
<dd>Output in C format</dd> 
<dt><code>-d</code></dt> 
<dd>Disassemble hexpair bytes. rasm2 -d 9090</dd> 
<dt><code>-D</code></dt> 
<dd>Disassemble showing hexpair and opcode</dd> 
<dt><code>-e</code></dt> 
<dd>Use big endian instead of little endian</dd> 
<dt><code>-E</code></dt> 
<dd>Output disassembled instructions in ESIL format</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd>Read data from file instead of ARG</dd> 
<dt><code>-F</code> <var>parser</var></dt> 
<dd>Specify parse plugin to be used (pseudo)</dd> 
<dt><code>-h</code></dt> 
<dd>Show usage help message</dd> 
<dt><code>-hh</code></dt> 
<dd>Show long help message including supported assembler directives</dd> 
<dt><code>-H</code> [var]</dt> 
<dd>Display variable</dd> 
<dt><code>-i</code> <var>len</var></dt> 
<dd>Ignore/skip N bytes from the beginning of the input buffer</dd> 
<dt><code>-j</code></dt> 
<dd>Output in json format</dd> 
<dt><code>-k</code> <var>kernel</var></dt> 
<dd>Select operating system (linux, windows, darwin, android, ios, ...)</dd> 
<dt><code>-l</code> <var>len</var></dt> 
<dd>Input/Output length</dd> 
<dt><code>-L</code> [name]</dt> 
<dd>List RArch plugins: (a=asm, d=disasm, e=esil, p=parse)</dd> 
<dt><code>-LL</code> [name]</dt> 
<dd>List RAsm parse plugins</dd> 
<dt><code>-N</code></dt> 
<dd>Don't load any plugin, same as R2_NOPLUGINS=1 or r2 -N</dd> 
<dt><code>-o</code> <var>ofile</var></dt> 
<dd>Output to file, for example 'rasm2 -Bf a.asm'</dd> 
<dt><code>-p</code></dt> 
<dd>Run SPP over input for assembly</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet output (handy for -L, -v, ...)</dd> 
<dt><code>-r</code></dt> 
<dd>Show output in r2 script</dd> 
<dt><code>-s</code> <var>addr</var></dt> 
<dd>Define initial start/seek address (default 0)</dd> 
<dt><code>-@</code> <var>addr</var></dt> 
<dd>Alias for -s</dd> 
<dt><code>-S</code> <var>syntax</var></dt> 
<dd>Select syntax output (intel, att, masm, ...)</dd> 
<dt><code>-v</code></dt> 
<dd>Show version information</dd> 
<dt><code>-w</code></dt> 
<dd>Describe opcode (what's op)</dd> 
<dt><code>-x</code></dt> 
<dd>Use hex dwords instead of hexpairs in the assembler output</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>R2_NOPLUGINS</code></dt> 
<dd>Do not load shared plugins (speedup loading)</dd> 
<dt><code>R2_PLUGINS_ORDER</code></dt> 
<dd>Plugin load order: i=internal, e=env, h=home, s=system; default=iehs; ? prints help</dd> 
<dt><code>R2_LOG_LEVEL</code></dt> 
<dd>Change the log level</dd> 
<dt><code>R2_DEBUG</code></dt> 
<dd>If defined, show error messages and crash signal</dd> 
<dt><code>R2_DEBUG_ASSERT</code></dt> 
<dd>Enables runtime assertions for debugging</dd> 
<dt><code>RASM2_ARCH</code></dt> 
<dd>Same as rasm2 -a</dd> 
<dt><code>RASM2_BITS</code></dt> 
<dd>Same as rasm2 -b</dd>
</dl> <h2>DIRECTIVES</h2>
<p>List the supported assembler and preprocessor directives with:</p>
<p> <br/> $ rasm2 -hh</p> <h2>EXAMPLES</h2>
<p>Assemble opcode:</p>
<p> <br/> $ rasm2 -a x86 -b 32 'mov eax, 33'</p>
<p>Disassemble opcode:</p>
<p> <br/> $ rasm2 -d 90</p>
<p>Show all supported architectures:</p>
<p> <br/> $ rasm2 -L</p>
<p>Assemble with specific syntax:</p>
<p> <br/> $ rasm2 -a x86 -b 32 -S att 'mov eax, 33'</p>
<p>Output in JSON format:</p>
<p> <br/> $ rasm2 -j -a x86 -b 32 'mov eax, 33'</p>
<p>Use big endian:</p>
<p> <br/> $ rasm2 -e -a arm -b 32 'add r0, r0, r1'</p>
<p>Disassemble and show ESIL output:</p>
<p> <br/> $ rasm2 -d -E 90</p> <h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>AUTHORS</h2>
<p>pancake &lt;pancake@nopcode.org&gt;</p>
