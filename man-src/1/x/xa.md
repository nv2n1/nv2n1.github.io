---

title: "xa(1)"
name: "xa"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xa/"
description: "xa – 6502/R65C02/65816 cross-assembler"
---

<p>xa – 6502/R65C02/65816 cross-assembler</p>
 <h2>SYNOPSIS</h2>
<pre><code>xa [OPTION]... FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>xa</b> is a multi-pass cross-assembler for the 8-bit processors in the 6502 series (such as the 6502, 65C02, 6504, 6507, 6510, 7501, 8500, 8501 and 8502), the Rockwell R65C02, and the 16-bit 65816 processor. For a description of syntax, see <b>ASSEMBLER SYNTAX</b> further in this manual page.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-E</b></dt> 
<dd>Do not stop after 20 errors, but show all errors.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-C</b></dt> 
<dd>No CMOS opcodes (default is to allow R65C02 opcodes).</dd> 
<dt><b>-W</b></dt> 
<dd>No 65816 opcodes (default).</dd> 
<dt><b>-w</b></dt> 
<dd>Allow 65816 opcodes.</dd> 
<dt><b>-B</b></dt> 
<dd>Show lines with block open/close (see <b>PSEUDO-OPS</b>).</dd> 
<dt><b>-c</b></dt> 
<dd>Produce o65 object files instead of executable files (no linking performed); files may contain undefined references.</dd> 
<dt><b>-o filename</b></dt> 
<dd>Set output filename. The default is <b>a.o65</b>; use the special filename <b>-</b> to output to standard output.</dd> 
<dt><b>-P filename</b></dt> 
<dd>Set listing filename. The default is none; use the special filename <b>-</b> to print the listing to standard output.</dd> 
<dt><b>-F format</b></dt> 
<dd>Set listing format; default is <b>plain</b>. The only other currently supported format is <b>html</b>.</dd> 
<dt><b>-e filename</b></dt> 
<dd>Set errorlog filename; default is none.</dd> 
<dt><b>-l filename</b></dt> 
<dd>Set labellist filename; default is none. This is the symbol table and can be used by disassemblers such as <b>dxa</b>(1) to reconstruct source.</dd> 
<dt><b>-r</b></dt> 
<dd>Add cross-reference list to labellist (requires <b>-l</b>).</dd> 
<dt><b>-Xcompatset</b></dt> 
<dd>Enables compatibility settings to become more (not fully!) compatible with other 6502 assemblers and codebases. Currently supported are compatibility sets <b>MASM</b>, <b>CA65</b> and <b>C</b>, with <b>XA23</b> available as a deprecated option for codebases relying on compatibility with the previous version of <b>xa</b>. Multiple compatibility sets may be specified and combined, e.g., <b>-XMASM</b> <b>-XXA23</b>.</dd>
<dd><b>-XMASM</b> allows colons to appear in comments for MASM compatibility. This does not affect colon interpretation elsewhere and may become the default in a future version.</dd> 
 
<dd><b>-XCA65</b> adds syntactic features more compatible with <b>ca65</b>(1). It permits <b>:=</b> for defining labels (instead of plain <b>=</b>), and adds support for unnamed labels and &quot;cheap&quot; local labels using the <b>@</b> character, but disables its other meaning for 24-bit mode (see <b>ASSEMBLER</b> <b>SYNTAX</b>).</dd> 
 
<dd><b>-XC</b> enables the usage of <b>0xHEX</b> and <b>0OCTAL</b> C-style number encodings.</dd> 
 
<dd><b>-XXA23</b> restores partial compatibility with <b>xa</b> 2.3.x. In particular, it uses <b>^</b> for generating control characters, disables escaped characters with <b>\</b>, allows nested multi-line comments, and disables all predefined <b>xa</b> preprocessor macros. Although some portions of this option remain supported syntax, the option itself is inherently deprecated and may be removed in the next 2.x or 3.x release.</dd></dl>
<dl> 
<dt><b>-a</b></dt> 
<dd>Support <b>ca65</b>(1)-style unnamed labels using colons, but not the remainder of the other supported <b>ca65</b>(1) features. This allows their use with 65816 mode, for example. Implies <b>-XMASM</b>.</dd> 
<dt><b>-M</b></dt> 
<dd>This option is deprecated and will be removed in a future version; use <b>-XMASM</b> instead. Allows colons to appear in comments for MASM compatibility. This does not affect colon interpretation elsewhere, and may become the default in a future version.</dd> 
<dt><b>-k</b></dt> 
<dd>Allow the carat (<b>^</b>) to mask a character with $1f/31. This can be used as a shorthand for control characters, such as <b>^m^j</b> becoming a carriage return followed by a linefeed.</dd> 
<dt><b>-R</b></dt> 
<dd>Start assembler in relocating mode, i.e. use segments.</dd> 
<dt><b>-U</b></dt> 
<dd>Do not allow undefined labels in relocating mode.</dd> 
<dt><b>-Llabel</b></dt> 
<dd>Defines <b>label</b> as an absolute (but undefined) label even when linking.</dd> 
<dt><b>-b? addr</b></dt> 
<dd>Set segment base for segment <b>?</b> to address <b>addr</b>. <b>?</b> should be t, d, b or z for text, data, bss or zero segments, respectively.</dd> 
<dt><b>-A addr</b></dt> 
<dd>Make text segment start at an address such that when the file starts at address <b>addr</b>, relocation is not necessary. Overrides <b>-bt</b>; other segments still have to be taken care of with <b>-b</b>.  </dd> 
<dt><b>-G</b></dt> 
<dd>Suppress list of exported globals.</dd> 
<dt><b>-DDEF=TEXT</b></dt> 
<dd>Define a preprocessor macro on the command line (see <b>PREPROCESSOR</b>).</dd> 
<dt><b>-I dir</b></dt> 
<dd>Add directory <b>dir</b> to the include path (before <b>XAINPUT</b>; see <b>ENVIRONMENT</b>).</dd> 
<dt><b>-O charset</b></dt> 
<dd>Define the output charset for character strings. Currently supported are ASCII (default), PETSCII (Commodore ASCII), PETSCREEN (Commodore screen codes) and HIGH (set high bit on all characters).</dd> 
<dt><b>-p?</b></dt> 
<dd>Set the alternative preprocessor character to <b>?</b>. This is useful when you wish to use <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) and the built-in preprocessor at the same time (see <b>PREPROCESSOR</b>). Characters may need to be quoted for your shell (example: <b>-p'~'</b> ).</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options (<b>-?</b> is a synonym).</dd> 
<dt><b>--version</b></dt> 
<dd>Show version of program.  </dd>
</dl> <h2>ASSEMBLER SYNTAX</h2>
<p>An introduction to 6502 assembly language programming and mnemonics is beyond the scope of this manual page. We invite you to investigate any number of the excellent books on the subject; one useful title is &quot;Machine Language For Beginners&quot; by Richard Mansfield (COMPUTE!), covering the Atari, Commodore and Apple 8-bit systems, and is widely available on the used market.</p>
<p><b>xa</b> supports both the standard NMOS 6502 opcodes as well as the Rockwell CMOS opcodes used in the 65C02 (R65C02). With the <b>-w</b> option, <b>xa</b> will also accept opcodes for the 65816. NMOS 6502 undocumented opcodes are intentionally not supported, and should be entered manually using the <b>.byte</b> pseudo-op (see <b>PSEUDO-OPS</b>). Due to conflicts between the R65C02 and 65816 instruction sets and undocumented instructions on the NMOS 6502, their use is discouraged.</p>
<p>In general, <b>xa</b> accepts the more-or-less standard 6502 assembler format as popularised by MASM and TurboAssembler. Values and addresses can be expressed either as literals, or as expressions; to wit,</p>
<dl> 
<dt><b>123</b></dt> 
<dd>decimal value</dd> 
<dt><b>$234</b></dt> 
<dd>hexadecimal value (<b>0x234</b> accepted with <b>-XC</b>)</dd> 
<dt><b>&amp;123</b></dt> 
<dd>octal (<b>0123</b> accepted with <b>-XC</b>)</dd> 
<dt><b>%010110</b></dt> 
<dd>binary</dd> 
<dt><b>*</b></dt> 
<dd>current value of the program counter</dd>
</dl>
<p>The ASCII value of any quoted character is inserted directly into the program text (example: <b>&quot;A&quot;</b> inserts the byte &quot;A&quot; into the output stream); see also the <b>PSEUDO-OPS</b> section. This is affected by the currently selected character set, if any.</p>
<p><b>Labels</b> define locations within the program text, just as in other multi-pass assemblers. A label is defined by anything that is not an opcode; for example, a line such as</p>
<dl> 
 
<dd><b>label1 lda #0</b></dd>
</dl>
<p>defines <b>label1</b> to be the current location of the program counter (thus the address of the <b>LDA</b> opcode). A label can be explicitly defined by assigning it the value of an expression, such as</p>
<dl> 
 
<dd><b>label2 = $d000</b></dd>
</dl>
<p>which defines <b>label2</b> to be the address $d000, namely, the start of the VIC-II register block on Commodore 64 computers. The program counter <b>*</b> is considered to be a special kind of label, and can be assigned to with statements such as</p>
<dl> 
 
<dd><b>* = $c000</b></dd>
</dl>
<p>which sets the program counter to decimal location 49152. If <b>-XCA65</b> is specified, you can also use <b>:=</b> as well as <b>=</b>.</p>
<p>With the exception of the program counter, labels cannot be assigned multiple times. To explicitly declare redefinition of a label, place a - (dash) before it, e.g.,</p>
<dl> 
 
<dd><b>-label2 = $d020</b></dd>
</dl>
<p>which sets <b>label2</b> to the Commodore 64 border colour register. The scope of a label is affected by the block it resides within (see <b>PSEUDO-OPS</b> for block instructions). A label may also be hard-specified with the <b>-L</b> command line option.</p>
<p>Redefining a label does not change previously assembled code that used the earlier value. Therefore, because the program counter is a special type of label, changing the program counter to a lower value does not reorder code assembled previously and changing it to a higher value does not issue padding to put subsequent code at the new location. This is intentional behaviour to facilitate generating relocatable and position-independent code, but can differ from other assemblers which use this behaviour for linking. However, it is possible to use pseudo-ops to simulate other assemblers' behaviour and use <b>xa</b> as a linker; see <b>PSEUDO-OPS</b> and <b>LINKING</b>.</p>
<p>If <b>-XCA65</b> or <b>-a</b> is specified, &quot;unnamed&quot; labels may be specified with <b>:</b> (i.e., no label, just a colon); branches may then reference these unnamed labels with a colon and plus signs for forward branching or minus signs for backward branching. For example (from the <b>ca65</b>(1) documentation),</p>
<p> <br/> : lda (ptr1),y ; #1 <br/> cmp (ptr2),y <br/> bne :+ ; -&gt; #2 <br/> tax <br/> beq :+++ ; -&gt; #4 <br/> iny <br/> bne :- ; -&gt; #1 <br/> inc ptr1+1 <br/> inc ptr2+1 <br/> bne :- ; -&gt; #1</p>
<p> <br/> : bcs :+ ; #2 -&gt; #3 <br/> ldx #$FF <br/> rts</p>
<p> <br/> : ldx #$01 ; #3 <br/> : rts ; #4</p>
<p>Additionally, in <b>-XCA65</b> mode, &quot;cheap&quot; local labels may be used, marked by the <b>@</b> prefix. These temporary labels exist only between two regular labels and automatically go out of scope with the next regular label. This allows, with reasonable care, reuse of common label names like &quot;loop.&quot;</p>
<p>For those instructions where the accumulator is the implied argument (such as <b>asl</b> and <b>lsr</b>; <b>inc</b> and <b>dec</b> on R65C02; etc.), the idiom of explicitly specifying the accumulator with <b>a</b> is unnecessary as the proper form will be selected if there is no explicit argument. In fact, for consistency with label handling, if there is a label named <b>a</b>, this will actually generate code referencing that label as a memory location and not the accumulator. Otherwise, the assembler will complain.</p>
<p>Labels and opcodes may take <b>expressions</b> as their arguments to allow computed values, and may themselves reference other labels and/or the program counter. An expression such as <b>lab1+1</b> (which operates on the current value of label <b>lab1</b> and increments it by one) may use the following operands, given from highest to lowest priority:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>multiplication (priority 10)</dd> 
<dt><b>/</b></dt> 
<dd>integer division (priority 10)</dd> 
<dt><b>+</b></dt> 
<dd>addition (priority 9)</dd> 
<dt><b>-</b></dt> 
<dd>subtraction (9)</dd> 
<dt><b>&lt;&lt;</b></dt> 
<dd>shift left (8)</dd> 
<dt><b>&gt;&gt;</b></dt> 
<dd>shift right (8)</dd> 
<dt><b>&gt;= =&gt;</b></dt> 
<dd>greater than or equal to (7)</dd> 
<dt><b>&gt;</b></dt> 
<dd>greater than (7)</dd> 
<dt><b>&lt;= =&lt;</b></dt> 
<dd>less than or equal to (7)</dd> 
<dt><b>&lt;</b></dt> 
<dd>less than (7)</dd> 
<dt><b>=</b></dt> 
<dd>equal to (6); <b>==</b> also accepted</dd> 
<dt><b>&lt;&gt; &gt;&lt;</b></dt> 
<dd>does not equal (6); <b>!=</b> also accepted</dd> 
<dt><b>&amp;</b></dt> 
<dd>bitwise AND (5)</dd> 
<dt><b>^</b></dt> 
<dd>bitwise XOR (4)</dd> 
<dt><b>|</b></dt> 
<dd>bitwise OR (3)</dd> 
<dt><b>&amp;&amp;</b></dt> 
<dd>logical AND (2)</dd> 
<dt><b>||</b></dt> 
<dd>logical OR (1)</dd>
</dl>
<p>Parentheses are valid. When redefining a label, combining arithmetic or bitwise operators with the = (equals) operator such as <b>+=</b> and so on are valid, e.g.,</p>
<dl> 
 
<dd><b>-redeflabel += (label12/4)</b></dd>
</dl>
<p>Normally, <b>xa</b> attempts to ascertain the value of the operand and (when referring to a memory location) use zero page, 16-bit or (for 65816) 24-bit addressing where appropriate and where supported by the particular opcode. This generates smaller and faster code, and is almost always preferable.</p>
<p>Nevertheless, you can use these prefix operators to force a particular rendering of the operand. Those that generate an eight bit result can also be used in 8-bit addressing modes, such as immediate and zero page.</p>
<dl> 
<dt><b>&lt;</b></dt> 
<dd>low byte of expression, e.g., <b>lda #&lt;vector</b></dd> 
<dt><b>&gt;</b></dt> 
<dd>high byte of expression</dd> 
<dt><b>!</b></dt> 
<dd>in situations where the expression could be understood as either an absolute or zero page value, do not attempt to optimize to a zero page argument for those opcodes that support it (i.e., keep as 16 bit word)</dd> 
<dt><b>@</b></dt> 
<dd>render as 24-bit quantity for 65816, even if smaller than 24 bits (must specify <b>-w</b> command-line option, must not specify <b>-XCA65</b>)</dd> 
<dt><b>`</b></dt> 
<dd>force further optimization, even if the length of the instruction cannot be reliably determined (see <b>NOTES'N'BUGS</b>)</dd>
</dl>
<p>Expressions can occur as arguments to opcodes or within the preprocessor (see <b>PREPROCESSOR</b> for syntax). For example,</p>
<dl> 
 
<dd><b>lda label2+1</b></dd>
</dl>
<p>takes the value at <b>label2+1</b> (using our previous label's value, this would be $d021), and will be assembled as <b>$ad $21 $d0</b> to disk. Similarly,</p>
<dl> 
 
<dd><b>lda #&lt;label2</b></dd>
</dl>
<p>will take the lowest 8 bits of <b>label2</b> (i.e., $20), and assign them to the accumulator (assembling the instruction as <b>$a9 $20</b> to disk).</p>
<p>Comments are specified with a semicolon (;), such as</p>
<dl> 
 
<dd><b>;this is a comment</b></dd>
</dl>
<p>They can also be specified in the C language style, using <b>/* */</b> and <b>//</b> which are understood at the <b>PREPROCESSOR</b> level (q.v.).</p>
<p>Normally, the colon (:) separates statements, such as</p>
<dl> 
 
<dd><b>label4 lda #0:sta $d020</b></dd>
</dl>
<p>or</p>
<dl> 
 
<dd><b>label2: lda #2</b></dd>
</dl>
<p>(note the use of a colon for specifying a label, similar to some other assemblers, which <b>xa</b> also understands with or without the colon). This also applies to semicolon comments, such that</p>
<dl> 
 
<dd><b>; a comment:lda #0</b></dd>
</dl>
<p>is understood as a comment followed by an opcode. To defeat this, use the <b>-XMASM</b> compatibility mode to allow colons within comments; this may become the default in a future version. Colon statement separation does not apply to <b>/* */</b> and <b>//</b> comments, which are dealt with at the preprocessor level (q.v.).</p>
 <h2>PSEUDO-OPS</h2>
<p><b>Pseudo-ops</b> are false opcodes used by the assembler to denote meta- or inlined commands. Like most assemblers, <b>xa</b> has a rich set.</p>
<dl> 
<dt><b>.byt value1,value2,value3,...</b></dt> 
<dd>Specifies a string of bytes to be directly placed into the assembled object. The arguments may be expressions. Any number of bytes can be specified.</dd> 
<dt><b>.asc &quot;text1&quot; ,&quot;text2&quot;,...</b></dt> 
<dd>Specifies a character string which will be inserted into the assembled object. Strings are understood according to the currently specified character set; for example, if ASCII is specified, they will be rendered as ASCII, and if PETSCII is specified, they will be translated into the equivalent Commodore ASCII equivalent. Other non-standard ASCIIs such as ATASCII for Atari computers should use the ASCII equivalent characters; graphic and control characters should be specified explicitly using <b>.byt</b> for the precise character you want. Note that when specifying the argument of an opcode, <b>.asc</b> is not necessary; the quoted character can simply be inserted (e.g., <b>lda #&quot;A&quot;</b> ), and is also affected by the current character set. Any number of character strings can be specified.</dd>
</dl>
<p><b>.byt</b> and <b>.asc</b> are synonymous, so you can mix things such as <b>.byt $43, 22, &quot;a character string&quot;</b> and get the expected result. The string is subject to the current character set, but the remaining bytes are inserted without modification.</p>
<dl> 
<dt><b>.aasc &quot;text1&quot; ,&quot;text2&quot;,...</b></dt> 
<dd>Specifies a character string that is <b>always</b> rendered in true ASCII regardless of the current character set. Like <b>.asc</b>, it is synonymous with <b>.byt</b>.</dd> 
<dt><b>.word value1,value2,value3...</b></dt> 
<dd>Specifies a string of 16-bit words to be placed into the assembled object in 6502 little-endian format (that is, low-byte/high-byte). The arguments may be expressions. Any number of words can be specified.</dd> 
<dt><b>.dsb length,fillbyte</b></dt> 
<dd>Specifies a data block; a total of <b>length</b> repetitions of <b>fillbyte</b> will be inserted into the assembled object. For example, <b>.dsb 5,$10</b> will insert five bytes, each being 16 decimal, into the object. The arguments may be expressions. If only a single argument is provided, then the argument is treated as a number of null bytes to insert. See <b>LINKING</b> for how to use this pseudo-op to link multiple objects.</dd> 
<dt><b>.bin offset,length,&quot;filename&quot;</b></dt> 
<dd>Inlines a binary file without further interpretation specified by <b>filename</b> from offset <b>offset</b> (relative to the beginning of the file) for <b>length</b> bytes. This allows you to insert data such as a previously assembled object file or an image or other binary data structure, inlined directly into this file's object. If <b>length</b> is zero, then the length of <b>filename</b>, minus the offset, is used instead. The arguments may be expressions. See <b>LINKING</b> for how to use this pseudo-op to link multiple objects.</dd> 
<dt><b>.(</b></dt> 
<dd>Opens a new block for scoping. Within a block, all labels defined are local to that block and any sub-blocks, and go out of scope as soon as the enclosing block is closed (i.e., lexically scoped). All labels defined outside of the block are still visible within it. To explicitly declare a global label within a block, precede the label with <b>+</b> or precede it with <b>&amp;</b> to declare it within the previous level only (or globally if you are only one level deep). Sixteen levels of scoping are permitted.</dd>
<dd><b>.block</b> is accepted as a synonym for <b>.(</b>, as well as <b>.proc</b> (but you cannot specify an explicit scope name as in <b>ca65</b>; only anonymous blocks are supported).</dd></dl>
<dl> 
<dt><b>.)</b></dt> 
<dd>Closes a block. <b>.bend</b> or <b>.endproc</b> are accepted as synonyms.</dd> 
<dt><b>.as .al .xs .xl</b></dt> 
<dd>Only relevant in 65816 mode (with the <b>-w</b> option specified). These pseudo-ops set what size accumulator and X/Y-register should be used for future instructions; <b>.as</b> and <b>.xs</b> set 8-bit operands for the accumulator and index registers, respectively, and <b>.al</b> and <b>.xl</b> set 16-bit operands. These pseudo-ops on purpose do not automatically issue <b>sep</b> and <b>rep</b> instructions to set the specified width in the CPU; set the processor bits as you need, or consider constructing a macro. <b>.al</b> and <b>.xl</b> generate errors if <b>-w</b> is not specified.</dd> 
<dt><b>.assert expression,&quot;message&quot;</b></dt> 
<dd>Evaluates <b>expression</b> and if it is false (i.e., evaluates to zero), prints <b>message</b> as a fatal error, terminating assembly immediately. For example, a block of assembly code that creates high ROM might have</dd>
<dd>.assert *&lt;$fffa, &quot;hit vectors&quot;</dd> 
 
<dd>to ensure that assembled code does not leak into the 6502 high vectors. If the preceding code is too long, the assertion will be false, and the condition will be detected in a controlled fashion. Any operation may be used as part of the expression, including logical comparisons such as <b>=</b>, <b>==</b>, <b>&lt;</b>, <b>&lt;=</b>, <b>&gt;</b>, <b>&gt;=</b>, <b>!=</b> and <b>&lt;&gt;</b>.</dd></dl>
<dl> 
<dt><b>.include filename</b></dt> 
<dd>Includes another file in place of the pseudo-op, as if the preprocessor had done so with an <b>#include</b> directive (see <b>PREPROCESSOR</b>), but at the assembler phase after preprocessing has already occurred.  </dd>
</dl>
<p>The following pseudo-op applies to listing mode.</p>
<dl> 
<dt><b>.listbytes number</b></dt> 
<dd>In the listing output, sets the maximum number of hex bytes to be printed in the listing for pseudo-ops like <b>.byt</b>, by default 8. The special argument <b>unlimited</b> sets no upper limit. If listing mode is disabled, this pseudo-op has no observable effect.  </dd>
</dl>
<p>The following pseudo-ops apply primarily to relocatable <b>.o65</b> objects. A full discussion of the relocatable format is beyond the scope of this manpage; see <b>http://www.6502.org/users/andre/o65/</b> for the most current specification.</p>
<dl> 
<dt><b>.text .data .bss .zero</b></dt> 
<dd>These pseudo-ops switch between the different segments, <b>.text</b> being the actual code section, <b>.data</b> being the data segment, <b>.bss</b> being uninitialized label space for allocation and <b>.zero</b> being uninitialized zero page space for allocation. In <b>.bss</b> and <b>.zero</b>, only labels are evaluated. These pseudo-ops are valid in relocating and absolute modes.</dd> 
<dt><b>.code</b></dt> 
<dd>For <b>ca65</b> compatibility, this is currently mapped to <b>.text</b>.</dd> 
<dt><b>.zeropage</b></dt> 
<dd>For <b>ca65</b> compatibility, this is currently mapped to <b>.zero</b>.</dd> 
<dt><b>.align value</b></dt> 
<dd>Aligns the current segment to a byte boundary (2, 4 or 256) as specified by <b>value</b> (and places it in the header when relocating mode is enabled). Other values generate an error.</dd> 
<dt><b>.fopt type, value1, value2, value3, ...</b></dt> 
<dd>Acts like <b>.byt/.asc</b> except that the values are embedded into the object file as file options. The argument <b>type</b> is used to specify the file option being referenced. A table of these options is in the relocatable o65 file format description. The remainder of the options are interpreted as values to insert. Any number of values may be specified, and may also be strings.</dd> 
<dt><b>.import label1, label2, label3, ...</b></dt> 
<dd>Defines the given labels as global labels which are imported and resolved during the link stage, like the <b>-L</b> command line parameter.</dd> 
<dt><b>.importzp label1, label2, label3, ...</b></dt> 
<dd>Analogous to <b>.import</b>, except that it only imports zeropage labels (i.e., byte values).  </dd>
</dl> <h2>PREPROCESSOR</h2>
<p><b>xa</b> implements a preprocessor very similar to that of the C-language preprocessor <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) and many oddiments apply to both. For example, as in C, the use of <b>/* */</b> for comment delimiters is also supported in <b>xa</b>, and so are comments using the double slash <b>//</b>. The preprocessor also supports continuation lines, i.e., lines ending with a backslash (\); the following line is then appended to it as if there were no dividing newline. This too is handled at the preprocessor level.</p>
<p>For reasons of memory and complexity, the full breadth of the <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) syntax is not fully supported. In particular, macro definitions may not be forward-defined (i.e., a macro definition can only reference a previously defined macro definition), except for macro functions, where recursive evaluation is supported; e.g., to <b>#define WW AA</b> , <b>AA</b> must have already been defined. Certain other directives are not supported, nor are most standard pre-defined macros, and there are other limits on evaluation and line length. Because the maintainers of <b>xa</b> recognize that some files will require more complicated preparsing than the built-in preprocessor can supply, the preprocessor will accept <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1)-style line/filename/flags output. When these lines are seen in the input file, <b>xa</b> will treat them as <b>cc</b> would, except that flags are ignored. <b>xa</b> does not accept files on standard input for parsing reasons, so you should dump your <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) output to an intermediate temporary file, such as</p>
<dl> 
 
<dd><b>cc -E test.s &gt; test.xa</b> <br/> <b>xa test.xa</b></dd>
</dl>
<p>No special arguments need to be passed to <b>xa</b>; the presence of <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) output is detected automatically.</p>
<p>Note that passing your file through <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) may interfere with <b>xa</b>'s own preprocessor directives. In this case, to mask directives from <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1), use the <b>-p</b> option to specify an alternative character instead of <b>#</b>, such as the tilde (e.g., <b>-p'~'</b> ). With this option and argument specified, then instead of <b>#include</b>, for example, you can also use <b>~include</b>, in addition to <b>#include</b> (which will also still be accepted by the <b>xa</b> preprocessor, assuming any survive <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1)). Any character can be used, although frankly pathologic choices may lead to amusing and frustrating glitches during parsing. You can also use this option to defer preprocessor directives that <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) may interpret too early until the file actually gets to <b>xa</b> itself for processing.</p>
<p>The following predefined macros are supported, except if <b>-XXA23</b> is specified:</p>
<dl> 
<dt><b>XA_MAJOR</b></dt> 
<dd>The current major version of <b>xa</b>.</dd> 
<dt><b>XA_MINOR</b></dt> 
<dd>The current minor version of <b>xa</b>.</dd>
</dl>
<p>The following preprocessor directives are supported:</p>
<dl> 
<dt><b>#include &quot;filename&quot;</b></dt> 
<dd>Inserts the contents of file <b>filename</b> at this position. If the file is not found, it is searched using paths specified by the <b>-I</b> command line option or the environment variable <b>XAINPUT</b> (q.v.). When inserted, the file will also be parsed for preprocessor directives.</dd> 
<dt><b>#echo comment</b></dt> 
<dd>Inserts comment <b>comment</b> into the errorlog file, specified with the <b>-e</b> command line option.</dd> 
<dt><b>#print expression</b></dt> 
<dd>Computes the value of expression <b>expression</b> and prints it into the errorlog file.</dd> 
<dt><b>#error message</b></dt> 
<dd>Displays the message as an error and terminates assembly.</dd> 
<dt><b>#define DEFINE text</b></dt> 
<dd>Equates macro <b>DEFINE</b> with text <b>text</b> such that wherever <b>DEFINE</b> appears in the assembly source, <b>text</b> is substituted in its place (just like <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) would do). In addition, <b>#define</b> can specify macro functions like <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) such that a directive like <b>#define mult(a,b) ((a)*(b))</b> would generate the expected result wherever an expression of the form <b>mult(a,b)</b> appears in the source. This can also be specified on the command line with the <b>-D</b> option. The arguments of a macro function may be recursively evaluated, unlike other <b>#define</b>s; the preprocessor will attempt to re-evaluate any argument refencing another preprocessor definition up to ten times before complaining.</dd>
</dl>
<p>The following directives are conditionals. If the conditional is not satisfied, then the source code between the directive and its terminating <b>#endif</b> are expunged and not assembled. Up to fifteen levels of nesting are supported.</p>
<dl> 
<dt><b>#ifdef DEFINE</b></dt> 
<dd>True only if macro <b>DEFINE</b> is defined.</dd> 
<dt><b>#ifndef DEFINE</b></dt> 
<dd>The opposite; true only if macro <b>DEFINE</b> has not been previously defined.</dd> 
<dt><b>#if expression</b></dt> 
<dd>True if expression <b>expression</b> evaluates to non-zero. <b>expression</b> may reference other macros.</dd> 
<dt><b>#iflused label</b></dt> 
<dd>True if label <b>label</b> has been used (but not necessarily instantiated with a value). <i>This works on labels, not macros!</i></dd> 
<dt><b>#ifldef label</b></dt> 
<dd>True if label <b>label</b> is defined <i>and</i> assigned with a value. <i>This works on labels, not macros!</i></dd> 
<dt><b>#else</b></dt> 
<dd>Implements alternate path for a conditional block.</dd> 
<dt><b>#endif</b></dt> 
<dd>Closes a conditional block.</dd>
</dl>
<p>Unclosed conditional blocks at the end of included files generate warnings; unclosed conditional blocks at the end of assembly generate an error.</p>
<p><b>#iflused</b> and <b>#ifldef</b> are useful for building up a library based on labels. For example, you might use something like this in your library's code:</p>
<dl> 
 
<dd><b>#iflused label</b> <br/> <b>#ifldef label</b> <br/> <b>#echo label already defined, library function label cannot be inserted</b> <br/> <b>#else</b> <br/> <b>label /* your code */</b> <br/> <b>#endif</b> <br/> <b>#endif</b>  </dd>
</dl> <h2>LINKING</h2>
<p><b>xa</b> is oriented towards generating sequential binaries. Code is strictly emitted in order even if the program counter is set to a lower location than previously assembled code, and padding is not automatically emitted if the program counter is set to a higher location. Changing the program location only changes new labels for code that is subsequently emitted; previous emitted code remains unchanged. Fortunately, for many object files these conventions have no effect on their generation.</p>
<p>However, some applications may require generating an object file built from several previously generated components, and/or submodules which may need to be present at specific memory locations. With a minor amount of additional specification, it is possible to use <b>xa</b> for this purpose as well.</p>
<p>The first means of doing so uses the o65 format to make relocatable objects that in turn can be linked by <b><a href="/docs/linux/man/1-ldo65/">ldo65</a></b>(1) (q.v.).</p>
<p>The second means involves either assembled code, or insertion of previously built object or data files with <b>.bin</b>, using <b>.dsb</b> pseudo-ops with computed expression arguments to insert any necessary padding between them, in the sequential order they are to reside in memory. Consider this example:</p>
<p> <br/> .word $1000 <br/> * = $1000</p>
<p> <br/> ; this is your code at $1000 <br/> part1 rts <br/> ; this label marks the end of code <br/> endofpart1</p>
<p> <br/> ; DON'T PUT A NEW .word HERE! <br/> * = $2000 <br/> .dsb (*-endofpart1), 0 <br/> ; yes, set it again <br/> * = $2000</p>
<p> <br/> ; this is your code at $2000 <br/> part2 rts <br/>
</p>
<p>This example, written for Commodore microcomputers using a 16-bit starting address, has two &quot;modules&quot; in it: one block of code at $1000 (4096), indicated by the code between labels <b>part1</b> and <b>endofpart1</b>, and a second block at $2000 (8192) starting at label <b>part2</b>.</p>
<p>The padding is computed by the <b>.dsb</b> pseudo-op between the two modules. Note that the program counter is set to the new address and then a computed expression inserts the proper number of fill bytes from the end of the assembled code in part 1 up to the new program counter address. Since this itself advances the program counter, the program counter is reset again, and assembly continues.</p>
<p>When the object this source file generates is loaded, there will be an <b>rts</b> instruction at address 4096 and another at address 8192, with null bytes between them.</p>
<p>Should one of these areas need to contain a pre-built file, instead of assembly code, simply use a <b>.bin</b> pseudo-op to load whatever portions of the file are required into the output. The computation of addresses and number of necessary fill bytes is done in the same fashion.</p>
<p>Although this example used the program counter itself to compute the difference between addresses, you can use any label for this purpose, keeping in mind that only the program counter determines where relative addresses within assembled code are resolved.</p>
 <h2>ENVIRONMENT</h2>
<p><b>xa</b> utilises the following environment variables, if they exist:</p>

<dl> 
<dt><b>XAINPUT</b></dt> 
<dd>Include file path; components should be separated by `,'.</dd> 
<dt><b>XAOUTPUT</b></dt> 
<dd>Output file path.  </dd>
</dl> <h2>NOTES'N'BUGS</h2>
<p>The R65C02 instructions <b>ina</b> (often rendered <b>inc</b> <b>a</b>) and <b>dea</b> (<b>dec</b> <b>a</b>) must be rendered as bare <b>inc</b> and <b>dec</b> instructions respectively.</p>
<p>The 65816 instructions <b>mvn</b> and <b>mvp</b> use two eight bit parameters, the only instructions in the entire instruction set to do so. Older versions of <b>xa</b> took a single 16-bit absolute value. As of 2.4.0, this old syntax is no longer accepted.</p>
<p>Forward-defined labels -- that is, labels that are defined after the current instruction is processed -- cannot be optimized into zero page instructions even if the label does end up being defined as a zero page location, because the assembler does not know the value of the label in advance during the first pass when the length of an instruction is computed. On the second pass, a warning will be issued when an instruction that could have been optimized can't be because of this limitation. (Obviously, this does not apply to branching or jumping instructions because they're not optimizable anyhow, and those instructions that can <i>only</i> take an 8-bit parameter will always be casted to an 8-bit quantity.) If the label cannot otherwise be defined ahead of the instruction, the backtick prefix <b>`</b> may be used to force further optimization no matter where the label is defined as long as the instruction supports it. Indiscriminately forcing the issue can be fraught with peril, however, and is not recommended; to discourage this, the assembler will complain about its use in addressing mode situations where no ambiguity exists, such as indirect indexed, branching and so on.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-file65/">file65</a></b>(1), <b><a href="/docs/linux/man/1-ldo65/">ldo65</a></b>(1), <b><a href="/docs/linux/man/1-reloc65/">reloc65</a></b>(1), <b><a href="/docs/linux/man/1-uncpk/">uncpk</a></b>(1), <b>dxa</b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by David Weinehall &lt;tao@acc.umu.se&gt;, Andre Fachat &lt;fachat@web.de&gt; and Cameron Kaiser &lt;ckaiser@floodgap.com&gt;. Original xa package (C)1989-1997 Andre Fachat. Additional changes (C)1989-2024 Andre Fachat, Jolse Maginnis, David Weinehall, Cameron Kaiser. The official maintainer is Cameron Kaiser.</p>
 <h2>OVER 30 YEARS OF XA</h2>
<p>Yay us?</p>
 <h2>WEBSITE</h2>
<p>http://www.floodgap.com/retrotech/xa/</p>
