---
title: "radiff2(1)"
name: "radiff2"
section: "1"
letter: "r"
url: "/docs/linux/man/1-radiff2/"
description: "radiff2 – Binary Diffing Utility"
---

<p><code>radiff2</code> – Binary Diffing Utility</p><h2>SYNOPSIS</h2>
<table> <tr> <td><code>radiff2</code></td> <td>[<code>-abcCdDehiJjlmnoOprqsStuUvVxXzZ</code>] [<code>-A</code> [A]] [<code>-B</code> <var>addr</var>] [<code>-g</code> <var>sym</var>] [<code>-m</code> <var>mode</var>] [<code>-o</code> <var>offset</var>] [<code>-l</code> <var>length</var>] [<code>-t</code> <var>%</var>] [<code>-S</code> <var>name</var>] <var>file1 file2</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>A utility for diffing binary code and data within the Radare2 suite, supporting architecture and bits specification, delta diffing, and graph-based comparisons.</p>
<p>It supports a wide range of formats and features, including architecture and bits specification, delta diffing, graph diffing, and more.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code> <var>arch</var></dt> 
<dd>Specify architecture plugin to use (x86, arm, etc.).</dd> 
<dt><code>-A</code> [A]</dt> 
<dd>Run aaa or aaaa after loading each binary (see -C).</dd> 
<dt><code>-b</code> <var>bits</var></dt> 
<dd>Specify register size for architecture (16 (thumb), 32, 64, etc.).</dd> 
<dt><code>-B</code> <var>addr</var></dt> 
<dd>Define the base address to add the offsets when listing.</dd> 
<dt><code>-c</code> <var>cmd</var></dt> 
<dd>Run an r2 command on every RCore instance created.</dd> 
<dt><code>-C</code></dt> 
<dd>Graphdiff code (columns: off-A, match-ratio, off-B) (see -A).</dd> 
<dt><code>-d</code></dt> 
<dd>Use delta diffing.</dd> 
<dt><code>-D</code></dt> 
<dd>Show disasm instead of hexpairs.</dd> 
<dt><code>-e</code> <var>k=v</var></dt> 
<dd>Set eval config var value for all RCore instances.</dd> 
<dt><code>-f</code> <var>format</var></dt> 
<dd>Select output format (see -f help for details).</dd> 
<dt><code>-g</code> <var>sym</var></dt> 
<dd>Graph diff of [sym] or functions in [off1,off2].</dd> 
<dt><code>-i</code> <var>type</var></dt> 
<dd>Compare bin information (imports, exports, symbols, sections, etc.). See -i help for details.</dd> 
<dt><code>-j</code></dt> 
<dd>Output in JSON format.</dd> 
<dt><code>-l</code> <var>len</var></dt> 
<dd>Specify final offset (length) for diffing, can use A:B format to specify different lengths for each file.</dd> 
<dt><code>-m</code> <var>mode</var></dt> 
<dd>Choose the graph output mode (aditsjJ). See -m help for details.</dd> 
<dt><code>-n</code></dt> 
<dd>Count number of changes.</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>Specify initial offset for diffing, can use A:B format to specify different offsets for each file.</dd> 
<dt><code>-O</code></dt> 
<dd>Code diffing with opcode bytes only.</dd> 
<dt><code>-p</code></dt> 
<dd>Use physical addressing (io.va=false) (only for radiff2 -AC).</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode (disable colors, reduce output).</dd> 
<dt><code>-r</code></dt> 
<dd>Output in radare commands.</dd> 
<dt><code>-s</code></dt> 
<dd>Compute edit distance (no substitution, Eugene W. Myers O(ND) diff algorithm).</dd> 
<dt><code>-ss</code></dt> 
<dd>Compute Levenshtein edit distance (substitution is allowed, O(N^2)).</dd> 
<dt><code>-S</code> <var>name</var></dt> 
<dd>Sort code diff (name, namelen, addr, size, type, dist) (only for -C or -g).</dd> 
<dt><code>-t</code> <var>%</var></dt> 
<dd>Set threshold for code diff (default is 70%).</dd> 
<dt><code>-T</code></dt> 
<dd>Analyze files in threads (EXPERIMENTAL, 30% faster and crashy).</dd> 
<dt><code>-u</code></dt> 
<dd>Unified output (---+++).</dd> 
<dt><code>-U</code></dt> 
<dd>Unified output using system 'diff'.</dd> 
<dt><code>-v</code></dt> 
<dd>Show version information.</dd> 
<dt><code>-V</code></dt> 
<dd>Be verbose (current only for -s).</dd> 
<dt><code>-x</code></dt> 
<dd>Show two-column hexdump diffing.</dd> 
<dt><code>-X</code></dt> 
<dd>Use xpatch format for the diffing output.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>No environment variables are used.</p> <h2>GRAPH OUTPUT FORMATS (-m [mode])</h2>
<dl> 
<dt><code>-a</code></dt> 
<dd>ASCII art (default).</dd> 
<dt><code>-s</code></dt> 
<dd>r2 commands.</dd> 
<dt><code>-d</code></dt> 
<dd>Graphviz dot.</dd> 
<dt><code>-g</code></dt> 
<dd>Graph Modelling Language (GML).</dd> 
<dt><code>-j</code></dt> 
<dd>JSON.</dd> 
<dt><code>-J</code></dt> 
<dd>JSON with disassembly.</dd> 
<dt><code>-k</code></dt> 
<dd>sdb key-value.</dd> 
<dt><code>-t</code></dt> 
<dd>Tiny ASCII art.</dd> 
<dt><code>-i</code></dt> 
<dd>Interactive ASCII art.</dd>
</dl> <h2>USAGE EXAMPLES</h2>
<dl> 
<dt>Comparing two binaries</dt> 
<dd>$ radiff2 bin1 bin2</dd> 
<dt>Using graph diffing to compare functions by name</dt> 
<dd>$ radiff2 -g main bin1 bin2</dd> 
<dt>Counting the number of changes between two binaries</dt> 
<dd>$ radiff2 -n bin1 bin2</dd> 
<dt>Outputting the diff in a unified format</dt> 
<dd>$ radiff2 -u bin1 bin2</dd> 
<dt>Comparing the opcodes of two functions</dt> 
<dd>$ radiff2 -O bin1 bin2</dd> 
<dt>Compare specific sections of binaries with custom offsets</dt> 
<dd>$ radiff2 -o 0x1000 bin1 bin2</dd> 
<dt>Compare different sections with different offsets</dt> 
<dd>$ radiff2 -o 0x1000:0x2000 bin1 bin2</dd> 
<dt>Compare specific lengths from given offsets</dt> 
<dd>$ radiff2 -o 0x1000 -l 0x500 bin1 bin2</dd>
</dl> <h2>RADARE2 COMMANDS</h2>
<p>The 'c' command in r2 is used for various comparison operations within data inside the same file. Here are some examples of its usage:</p>
<dl> 
<dt>Compare a plain string with escaped chars</dt> 
<dd>c &quot;string to compare&quot;</dd> 
<dt>Compare byte at a specific address with current offset</dt> 
<dd>c1 0x100</dd> 
<dt>Compare block size bytes from current offset and the 0x100 offset</dt> 
<dd>cc 0x100</dd> 
<dt>Unified diff of disassembly from current seek and given address</dt> 
<dd>cud 0x200 @ 0x100</dd> 
<dt>Compare memory hexdumps in unified diff format</dt> 
<dd>cu 0x100 @ 0x200</dd>
</dl><p>For more detailed usage of the 'c' command, refer to the `c[?dfx] [argument]` help section.</p><h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>WWW</h2>
<p>https://www.radare.org/</p> <h2>AUTHOR</h2>
<p>pancake &lt;pancake@nopcode.org&gt;</p>
