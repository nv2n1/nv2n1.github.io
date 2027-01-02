---
title: "x86_init(3)"
name: "x86_init"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x86_init/"
description: "x86_init, x86_cleanup – initialize and cleanup libdisasm"
---

<p>x86_init, x86_cleanup – initialize and cleanup libdisasm</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libdis.h&gt;
typedef void (*DISASM_REPORTER)( enum x86_report_codes code,
void * data, void * arg );
int x86_init( enum x86_options options, DISASM_REPORTER reporter,
void * arg);
int x86_cleanup(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>enum x86_options {</b> <br/> opt_none= 0, <br/> opt_ignore_nulls=1,	/* ignore sequences of &gt; 4 NULL bytes */ <br/> opt_16_bit=2,		/* 16-bit/DOS disassembly */ <br/> opt_unknown <br/> <b>};</b></p>
<p><b>enum x86_report_codes {</b> <br/> report_disasm_bounds, <br/> report_insn_bounds, <br/> report_invalid_insn, <br/> report_unknown <br/> <b>};</b></p> <h2>EXAMPLES</h2>
<p>The following provides a skeleton for initializing and terminating <br/> <b>libdisasm</b>:</p>
<p>void reporter( enum x86_report_codes code, void *data, void *arg ) { <br/> char * str = NULL; <br/> FILE *stream = (FILE *) arg; <br/> if (! stream ) stream = stderr;</p>
<p> <br/> /* here would could examine the error and do something useful; <br/> * instead we just print that an error occurred */ <br/> switch ( code ) { <br/> case report_disasm_bounds: <br/> str = &quot;Attempt to disassemble RVA &quot; <br/> &quot;beyond end of buffer&quot;; <br/> break; <br/> case report_insn_bounds: <br/> str = &quot;Instruction at RVA extends &quot; <br/> &quot;beyond buffer&quot;; <br/> break; <br/> case report_invalid_insn: <br/> str = &quot;Invalid opcode at RVA&quot;; <br/> break; <br/> case report_unknown: <br/> str = &quot;Unknown Error&quot;; <br/> break; <br/> }</p>
<p> <br/> fprintf(stream, &quot;ERROR ´%s:´ %p0, str, data); <br/> }</p>
<p>int main( int argc, char **argv ) { <br/> x86_init(opt_none, reporter, stderr);</p>
<p> <br/> /* disassembler code goes here */</p>
<p> <br/> x86_cleanup(); <br/> }</p> <h2>SEE ALSO</h2>
<p>libdisasm(7), x86_disasm(3), x86_format_insn(3), x86dis(1)</p>
