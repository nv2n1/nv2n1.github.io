---
title: "r_asm(3)"
name: "r_asm"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_asm/"
description: "r_asm – Assembler and disassembler library for radare2"
---

<p><code>r_asm</code> – Assembler and disassembler library for radare2</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_asm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_asm</code> API exposes radare2's high level assembler and disassembler primitives and the glue between them.</p>
<p>It is implemented as a frontend for the r_arch api that provides the architecture logic to encode and decode instructions. But offers support for multiline assembler with directive handling and pseudo disassembling and parsing plugins. Routines operate on the <var>RAsm</var> context which holds architecture configuration, current program counter and parser state. Results for multi-instruction operations are returned in <var>RAsmCode</var> objects which contain raw bytes, the disassembly text and per-assembly metadata.</p> <h2>INITIALIZATION</h2>
<p>Before assembling or disassembling you must create and configure an <var>RAsm</var> <code>r2</code> <var>RAsm</var> <code>r_asm_set_user_ptr</code>(<var>()</var>) <var>RCore</var></p>
<p>See the file some helpers (like address-size prediction) work correctly..</p>
 <pre>/* Initialization API (prototypes) */
RParse *r_parse_new (void);
void r_parse_free (RParse *p);

RAsm *r_asm_new (void);
void r_asm_free (RAsm *a);
void r_asm_set_user_ptr (RAsm *a, void *user);
bool r_asm_use (RAsm *a, const char *name);
int r_asm_set_bits (RAsm *a, int bits);
int r_asm_set_pc (RAsm *a, ut64 pc);</pre><p>Example initialization and cleanup:</p><pre>RAsm *a = r_asm_new();
/* choose architecture and word size */
r_asm_use (a, &quot;x86&quot;);
r_asm_set_bits (a, 64);
/* set current location for relative operands and disassembly helpers */
r_asm_set_pc (a, 0x1000);
/* when embedding in r2: r_asm_set_user_ptr (a, core); */

r_asm_free (a);</pre> <h2>ASSEMBLY</h2>
<p>The assembler API provides two levels of convenience. Use <code>r_asm_assemble</code>(<var>()</var>) when you need multi-line assembly, directive handling or want a <var>RAsmCode</var> result with both bytes and the produced assembly text. For single-line or binding-specific assembly callbacks use the lower-level encode callbacks that plugins expose. If you only need a raw buffer of bytes from a textual instruction, the utility <code>r_asm_from_string</code>(<var>()</var>)</p> <pre>/* Assembly API (prototypes) */
RAsmCode* r_asm_assemble (RAsm *a, const char *buf);
ut8 *r_asm_from_string (RAsm *a, ut64 addr, const char *b, int *l);
void r_asm_code_free (RAsm *acode);</pre><p>The assembler honors directives embedded in the input (such as <i>.bits</i>, <i>.arch</i>, <i>or</i> <i>.endian</i>) <i>and uses the configured parser plugin to support pseudo-instructions.</i></p><pre>/* assemble several instructions and inspect bytes */
RAsmCode *code = r_asm_assemble (a, &quot;mov rax, 420op&quot;);
if (code) {
    for (int i = 0; i &lt; code-&gt;len; i++) {
        printf (&quot;%02x &quot;, code-&gt;bytes[i]);
    }
    printf (&quot;%s0, code-&gt;assembly);
    r_asm_code_free (code);
}

/* get a plain buffer (useful for embedding into other APIs) */
int len;
ut8 *buf = r_asm_from_string (a, 0x1000, &quot;add eax, 1&quot;, &amp;len);
if (buf) { free (buf); }</pre> <h2>DISASSEMBLY</h2>
<p>There are two complementary disassembly APIs. The low-level <code>r_asm_disassemble</code>(<var>()</var>) <var>RAnalOp</var> <code>r_asm_mdisassemble</code>(<var>()</var>) <var>RAsmCode</var></p> <pre>/* Disassembly API (prototypes) */
int r_asm_disassemble (RAsm *a, RAnalOp *op, const ut8 *buf, int len);
RAsmCode* r_asm_mdisassemble (RAsm *a, const ut8 *buf, int len);
char *r_asm_tostring (RAsm *a, ut64 addr, const ut8 *b, int l);
RAsmCode* r_asm_mdisassemble_hexstr (RAsm *a, RParse *p, const char *hexstr);
void r_asm_op_init (RAnalOp *op);
void r_asm_op_fini (RAnalOp *op);</pre><p>The typical decoding loop used in <code>rasm2</code> and other tools calls <code>r_asm_disassemble</code>(<var>()</var>) repeatedly, updates the PC via <code>r_asm_set_pc</code>(<var>(),</var>) and finalizes each <var>RAnalOp</var> with <code>r_asm_op_fini</code>(<var>().</var>)</p><pre>/* decode a buffer instruction-by-instruction */
RAnalOp op;
int off = 0;
while (off &lt; buflen) {
    r_asm_op_init (&amp;op);
    r_asm_set_pc (a, base_addr + off);
    int sz = r_asm_disassemble (a, &amp;op, buf + off, buflen - off);
    if (sz &lt;= 0) { break; }
    printf (&quot;%s0, op.mnemonic);
    off += op.size;
    r_asm_op_fini (&amp;op);
}</pre> <p>For quick textual conversion of a byte buffer use <code>r_asm_tostring</code>(<var>()</var>) or <code>r_asm_mdisassemble</code>(<var>()</var>) ; to parse a hex string and optionally run the pseudo-assembly parser pass use <code>r_asm_mdisassemble_hexstr</code>(<var>().</var>)</p> <h2>PARSING</h2>
<p>The assembler includes a lightweight parse/filter layer used to transform or annotate the produced assembly. The <var>RParse</var> <code>r_asm_use_parser</code>(<var>().</var>)</p> <pre>/* Parsing API (prototypes) */
RParse *r_parse_new (void);
void r_parse_free (RParse *p);
bool r_asm_use_parser (RAsm *a, const char *name);
char *r_asm_parse_pseudo (RAsm *a, const char *data);</pre><p>Common usage patterns are: run <code>r_asm_mdisassemble_hexstr</code>(<var>()</var>) with an <var>RParse</var> instance to post-process a hex string, or call <code>r_asm_parse_pseudo</code>(<var>()</var>) on a previously decoded mnemonic to get a human-friendly representation (for example replacing memory operands with symbolic names). Example:</p><pre>RParse *p = r_parse_new();
p-&gt;pseudo = true; /* enable pseudo transformations */
RAsmCode *c = r_asm_mdisassemble_hexstr (a, p, &quot;4868 2a000000&quot;);
if (c) { printf (&quot;%s0, c-&gt;assembly); r_asm_code_free (c); }
r_parse_free (p);</pre> <h2>EXAMPLES</h2>
<p>Below are short examples that mirror patterns used across the codebase (see (libr/main/rasm2.c) and (libr/core/cmd_print.inc.c) for complete usages).</p>
<p>Assemble multiple lines and print the encoded bytes:</p> <pre>RAsmCode *ac = r_asm_assemble (a, &quot;.bits 640ov rax, 420op&quot;);
if (ac) {
    for (int i = 0; i &lt; ac-&gt;len; i++) printf (&quot;%02x&quot;, ac-&gt;bytes[i]);
    r_asm_code_free (ac);
}</pre> <p>Assemble and analyze instructions producing ESIL (pattern used by the <code>r2</code> commands that print analysis):</p> <pre>RAsmCode *acode = r_asm_assemble (a, &quot;mov rax, 420dd rax, 1&quot;);
if (acode) {
    RAnalOp aop = {0};
    int printed = 0;
    while (printed &lt; acode-&gt;len) {
        aop.size = 0;
        if (r_anal_op (anal, &amp;aop, base_addr, acode-&gt;bytes + printed, acode-&gt;len - printed,
                       R_ARCH_OP_MASK_ESIL) &gt; 0) {
            printf (&quot;%s0, R_STRBUF_SAFEGET (&amp;aop.esil));
        }
        printed += aop.size;
        r_anal_op_fini (&amp;aop);
    }
    r_asm_code_free (acode);
}</pre> <p>Disassemble a hex string and run the pseudo-parser (as used by the print command):</p> <pre>RParse *p = r_parse_new();
p-&gt;pseudo = true;
RAsmCode *c = r_asm_mdisassemble_hexstr (a, p, &quot;4868 2a000000&quot;);
if (c) { puts (c-&gt;assembly); r_asm_code_free (c); }
r_parse_free (p);</pre> <h2>SEE ALSO</h2>
<p>r_arch(3), r_anal(3), r_core(3)</p>
