---
title: "x86_format_insn(3)"
name: "x86_format_insn"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x86_format_insn/"
description: "x86_format_insn, x86_format_mnemonic, x86_format_operand, x86_format_header – generate a string representation of a disassembled instruction."
---

<p>x86_format_insn, x86_format_mnemonic, x86_format_operand, x86_format_header – generate a string representation of a disassembled instruction.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libdis.h&gt;
int x86_format_operand(x86_op_t *op, char *buf, int len,
enum x86_asm_format format);
int x86_format_mnemonic(x86_insn_t *insn, char *buf, int len,
enum x86_asm_format format );
int x86_format_insn(x86_insn_t *insn, char *buf, int len,
enum x86_asm_format format );
int x86_format_header( char *buf, int len,
enum x86_asm_format format);</code></pre><h2>DESCRIPTION</h2>
<p><b>x86_format_insn</b> generates an assembly-langauge representation of the disassembled instruction in the specified format. <b>x86_format_mnemonic</b> and <b></b> are called by <b>x86_format_operand</b> to format the instruction mnemonic and operands, respectively, but they may be invoked directly by the user. Each of these routines fills buffer <b>buf</b> of <b>len</b> bytes with an ASCII string representing the instruction, mnemonic, or operand. <br/> <b>x86_format_header</b> fills buffer <b>buf</b> of <b>len</b> bytes with a description of the specified format.</p>
<p>The following formats are available:</p>
<p>	<b>native_syntax</b> : Intel syntax with address and hex <br/> <b>intel_syntax</b> : Intel x86 syntax <br/> <b>att_syntax</b> : AT&amp;T Syntax <br/> <b>raw_syntax</b> : Pipe-delimited internal format <br/> <b>xml_syntax</b> : XML representation</p>
<p><b>Native</b> syntax uses dest, src ordering and displays <br/> the address, opcode bytes, and instruction in tab-delimited <br/> format: <br/> <b>&quot;ADDRESS\tBYTES\tMNEMONIC\tDEST\tSRC\tIMM&quot;</b></p>
<p><b>Intel</b> syntax uses dest, src ordering and displays the instruction in tab-and-comma delimited format: <br/> <b>&quot;MNEMONIC\tDEST, SRC, IMM&quot;</b></p>
<p><b>AT&amp;T</b> syntax uses src, destordering and displays the instruction in tab-and-comma delimited format: <br/> <b>&quot;MNEMONIC\tSRC, DEST, IMM&quot;</b></p>
<p><b>Raw</b> syntax displays all details of the instruction in pipe-delimited format: <br/> <b>&quot;ADDRESS|OFFSET|SIZE|BYTES|PREFIX|PREFIX_STRING|</b></p>
<p><b>XML</b> syntax displays all details of the instruction in XML format: <br/> GROUP|TYPE|NOTES|MNEMONIC|CPU|ISA|FLAGS_SET| <br/> FLAGS_TESTED|STACK_MOD|STACK_MOD_VAL&quot; <br/> [|OP_TYPE|OP_DATATYPE|OP_ACCESS|OP_FLAGS|OP]*&quot; <br/> <b>&quot;&lt;x86_insn&gt;</b> <br/> <b> &lt;address rva= offset= size= bytes=/&gt;</b> <br/> <b> &lt;prefix type= string=/&gt;</b> <br/> <b> &lt;mnemonic group= type= string= cpu= isa= note= /&gt;</b> <br/> <b> &lt;flags type=set&gt;</b> <br/> <b> &lt;flag name=&gt;</b> <br/> <b> &lt;/flags&gt;</b> <br/> <b> &lt;stack_mod val= &gt;</b> <br/> <b> &lt;flags type=tested&gt;</b> <br/> <b> &lt;flag name=&gt;</b> <br/> <b> &lt;/flags&gt;</b> <br/> <b> &lt;operand name=&gt;</b> <br/> <b> &lt;register name= type= size=/&gt;</b> <br/> <b> &lt;immediate type= value=/&gt;</b> <br/> <b> &lt;relative_offset value=/&gt;</b> <br/> <b> &lt;absolute_address value=&gt;</b> <br/> <b> &lt;segment value=/&gt;</b> <br/> <b> &lt;/absolute_address&gt;</b> <br/> <b> &lt;address_expression&gt;</b> <br/> <b> &lt;segment value=/&gt;</b> <br/> <b> &lt;base&gt;</b> <br/> <b> &lt;register name= type= size=/&gt;</b> <br/> <b> &lt;/base&gt;</b> <br/> <b> &lt;index&gt;</b> <br/> <b> &lt;register name= type= size=/&gt;</b> <br/> <b> &lt;/index&gt;</b> <br/> <b> &lt;scale&gt;</b> <br/> <b> &lt;immediate value=/&gt;</b> <br/> <b> &lt;/scale&gt;</b> <br/> <b> &lt;displacement&gt;</b> <br/> <b> &lt;immediate value=/&gt;</b> <br/> <b> &lt;address value=/&gt;</b> <br/> <b> &lt;/displacement&gt;</b> <br/> <b> &lt;/address_expression&gt;</b> <br/> <b> &lt;segment_offset&gt;</b> <br/> <b> &lt;address value=/&gt;</b> <br/> <b> &lt;/segment_offset&gt;</b> <br/> <b> &lt;/operand&gt;</b> <br/> <b> &lt;/x86_insn&gt;&quot;</b> <br/>
</p> <h2>EXAMPLES</h2>
<p>The following will print <b>insn</b> in Intel syntax:</p>
<p>void att_print( x86_insn_t *insn ) { <br/> char line[256]; <br/> x86_format_insn(insn, line, 256, intel_syntax); <br/> printf( &quot;%s\n&quot;, line); <br/> }</p>
<p>The following routine formats an instruction manually using AT&amp;T syntax:</p>
<p>void manual_print( x86_insn_t *insn, void *arg ) { <br/> char buf[128]; <br/> int i; <br/> printf(&quot;%08lX&quot;, insn-&gt;addr ); <br/> for ( i = 0; i &lt; 10; i++ ) { <br/> if ( i &lt; insn-&gt;size ) { <br/> printf(&quot; %02X&quot;, insn-&gt;bytes[i]); <br/> } else { <br/> printf(&quot; &quot;); <br/> } <br/> } <br/> x86_format_mnemonic( insn, buf, 128, att_syntax ); <br/> printf( &quot;\t%s\t&quot;, buf ); <br/> if ( insn-&gt;operands[op_src].type != op_unused ) { <br/> x86_format_operand( &amp;insn-&gt;operands[op_src], <br/> insn, buf, 128, att_syntax ); <br/> /* if src is present, so is dest */ <br/> printf(&quot;%s, &quot;, buf); <br/> } <br/> if ( insn-&gt;operands[op_dest].type != op_unused ) { <br/> x86_format_operand( &amp;insn-&gt;operands[op_dest], <br/> insn, buf, 128, att_syntax ); <br/> printf(&quot;%s&quot;, buf); <br/> } <br/> if ( insn-&gt;operands[op_imm].type != op_unused ) { <br/> x86_format_operand( &amp;insn-&gt;operands[op_imm], <br/> insn, buf, 128, att_syntax ); <br/> /* if src is present, so is dest */ <br/> printf(&quot;, %s&quot;, buf); <br/> } <br/> printf(&quot;\n&quot;); <br/> } <br/>
</p> <h2>SEE ALSO</h2>
<p>libdisasm(7), x86_disasm(3), x86_init(3), x86dis(1)</p>
