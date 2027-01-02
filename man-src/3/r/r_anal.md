---
title: "r_anal(3)"
name: "r_anal"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_anal/"
description: "r_anal – radare2 analysis library"
---

<p><code>r_anal</code> – radare2 analysis library</p> <h2>SYNOPSIS</h2>
<p>Include the public header for the analysis API and create an analysis context before calling other functions. A typical flow is: create an `RAnal` with `r_anal_new`, configure architecture and bitness with `r_anal_use` / `r_anal_set_bits`, then perform operation-level analysis with `r_anal_op` and higher-level analysis using function/block/ESIL APIs.</p><pre><code>#include &lt;r_anal.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_anal</code> library provides comprehensive binary analysis capabilities for radare2, including disassembly, function analysis, control flow graph construction, symbolic execution via ESIL (Evaluable Strings Intermediate Language), variable tracking, cross-references, metadata management, and type analysis.</p>
<p>The core structure is <var>RAnal</var>, which holds the analysis context including architecture configuration, function lists, basic blocks, ESIL emulator, registers, and various analysis options.</p> <h2>INITIALIZATION</h2>
<p>Initialization functions create and tear down the global analysis context used across radare2 components (core, visual, pseudo, etc.). Call `r_anal_new` once per context and `r_anal_free` when finished; bind per-core callbacks with `r_anal_bind` and select an architecture plugin with `r_anal_use`.</p>
<p><var>RAnal *</var> <code>r_anal_new</code>(<var>void</var>)</p>
<p>Creates a new analysis context with default settings. Initializes ESIL, registers, function and block storage, metadata spaces, and loads built-in plugins.</p>
<p><var>void</var> <code>r_anal_free</code>(<var>RAnal *anal</var>)</p>
<p>Frees all resources associated with the analysis context.</p>
<p><var>bool</var> <code>r_anal_use</code>(<var>RAnal *anal</var>, <var>const char *name</var>)</p>
<p>Loads and activates an analysis plugin by name (e.g., &quot;x86&quot;, &quot;arm&quot;).</p> <h2>FUNCTION ANALYSIS</h2>
<p>These APIs manage analyzed functions: creating, querying and iterating them. In practice `libr/core` queries functions with `r_anal_get_fcn_in` / `r_anal_get_function_at` when displaying or transforming code, and creates new functions with `r_anal_create_function` when importing symbols or recovering code.</p>
<p><var>RAnalFunction *</var> <code>r_anal_create_function</code>(<var>RAnal *anal</var>, <var>const char *name</var>, <var>ut64 addr</var>, <var>int type</var>, <var>RAnalDiff *diff</var>)</p>
<p>Creates and adds a new function to the analysis context.</p>
<p><var>RList *</var> <code>r_anal_get_functions_in</code>(<var>RAnal *anal</var>, <var>ut64 addr</var>)</p>
<p>Returns a list of functions containing the given address.</p>
<p><var>RAnalFunction *</var> <code>r_anal_get_function_at</code>(<var>RAnal *anal</var>, <var>ut64 addr</var>)</p>
<p>Returns the function with the specified entry point address.</p> <h2>BASIC BLOCK MANAGEMENT</h2>
<p>Basic block helpers let callers construct and manipulate the control-flow graph (CFG). Typical usage: recover blocks with `r_anal_create_block`, split or merge blocks while building CFGs, and query blocks from functions when rendering views or computing offsets.</p>
<p><var>RAnalBlock *</var> <code>r_anal_create_block</code>(<var>RAnal *anal</var>, <var>ut64 addr</var>, <var>ut64 size</var>)</p>
<p>Creates a new basic block at the given address and size.</p>
<p><var>RAnalBlock *</var> <code>r_anal_block_split</code>(<var>RAnalBlock *bb</var>, <var>ut64 addr</var>)</p>
<p>Splits a basic block at the specified address, returning the new block.</p>
<p><var>bool</var> <code>r_anal_block_merge</code>(<var>RAnalBlock *a</var>, <var>RAnalBlock *b</var>)</p>
<p>Merges block b into block a if they are contiguous and have identical function lists.</p> <h2>OPERATION ANALYSIS</h2>
<p>Operation-level analysis (`r_anal_op`) is the entry point for per-instruction work: it disassembles, decodes semantics and fills `RAnalOp`. GUI, disassembly and emulation code in `libr/core` call this repeatedly to render instructions or to feed ESIL emulation.</p>
<p><var>int</var> <code>r_anal_op</code>(<var>RAnal *anal</var>, <var>RAnalOp *op</var>, <var>ut64 addr</var>, <var>const ut8 *data</var>, <var>int len</var>, <var>RAnalOpMask mask</var>)</p>
<p>Analyzes a single instruction at the given address, populating the RAnalOp structure with disassembly and analysis information.</p>
<p><var>char *</var> <code>r_anal_op_tostring</code>(<var>RAnal *anal</var>, <var>RAnalOp *op</var>)</p>
<p>Converts an analyzed operation to its string representation.</p> <h2>VARIABLES</h2>
<p>Variable and type APIs are used to track function-local variables, arguments and their types. `r_anal_function_set_var` is commonly used when recovering stack or register variables; callers can rename variables or set types to improve pseudocode and decompilation results.</p>
<p><var>RAnalVar *</var> <code>r_anal_function_set_var</code>(<var>RAnalFunction *fcn</var>, <var>int delta</var>, <var>char kind</var>, <var>const char *type</var>, <var>int size</var>, <var>bool isarg</var>, <var>const char *name</var>)</p>
<p>Creates or updates a variable in a function.</p>
<p><var>bool</var> <code>r_anal_var_rename</code>(<var>RAnal *anal</var>, <var>RAnalVar *var</var>, <var>const char *new_name</var>)</p>
<p>Renames a variable.</p>
<p><var>void</var> <code>r_anal_var_set_type</code>(<var>RAnal *anal</var>, <var>RAnalVar *var</var>, <var>const char *type</var>)</p>
<p>Sets the type of a variable.</p> <h2>CROSS-REFERENCES</h2>
<p>Xref APIs record references between addresses (calls, jumps, data references). The core UI and analysis logic use `r_anal_xrefs_set` and `r_anal_xrefs_get` to display callers and to propagate dataflow information; set references when you discover a target during disassembly or relocation processing.</p>
<p><var>bool</var> <code>r_anal_xrefs_set</code>(<var>RAnal *anal</var>, <var>ut64 from</var>, <var>ut64 to</var>, <var>RAnalRefType type</var>)</p>
<p>Creates a cross-reference from one address to another.</p>
<p><var>bool</var> <code>r_anal_xrefs_setf</code>(<var>RAnal *anal</var>, <var>RAnalFunction *fcn</var>, <var>ut64 from</var>, <var>ut64 to</var>, <var>RAnalRefType type</var>)</p>
<p>Like r_anal_xrefs_set, but takes the calling function to skip hash lookups.</p>
<p><var>RVecAnalRef *</var> <code>r_anal_xrefs_get</code>(<var>RAnal *anal</var>, <var>ut64 to</var>)</p>
<p>Returns all cross-references pointing to the given address.</p> <h2>METADATA</h2>
<p>Metadata routines attach arbitrary typed information to addresses (names, comments, function prototypes, etc.). Use `r_meta_set` / `r_meta_get_at` to persist and query additional annotations discovered during analysis or imported from debug info.</p>
<p><var>bool</var> <code>r_meta_set</code>(<var>RAnal *a</var>, <var>RAnalMetaType type</var>, <var>ut64 addr</var>, <var>ut64 size</var>, <var>const char *str</var>)</p>
<p>Sets metadata at the specified address and size.</p>
<p><var>RAnalMetaItem *</var> <code>r_meta_get_at</code>(<var>RAnal *a</var>, <var>ut64 addr</var>, <var>RAnalMetaType type</var>, <var>ut64 *size</var>)</p>
<p>Retrieves metadata at the given address.</p> <h2>HINTS</h2>
<p>Hints let you provide the analyzer with guidance (bitness, architecture, alignment). `libr/core` often sets hints derived from sections, relocations or user commands so the analysis chooses the correct decoding and emulation models.</p>
<p><var>void</var> <code>r_anal_hint_set_bits</code>(<var>RAnal *a</var>, <var>ut64 addr</var>, <var>int bits</var>)</p>
<p>Sets a bitness hint at the specified address.</p>
<p><var>void</var> <code>r_anal_hint_set_arch</code>(<var>RAnal *a</var>, <var>ut64 addr</var>, <var>const char *arch</var>)</p>
<p>Sets an architecture hint at the specified address.</p> <h2>ESIL</h2>
<p>ESIL (the Evaluable Strings Intermediate Language) provides symbolic execution and emulation. Use `r_anal_esil_parse` / `r_anal_esil_run` to evaluate instruction effects, and `r_anal_esil_cfg_expr` to build a small CFG from ESIL expressions when you need to simulate sequences or compute register/stack deltas.</p>
<p><var>bool</var> <code>r_anal_esil_parse</code>(<var>REsil *esil</var>, <var>const char *expr</var>)</p>
<p>Parses and executes an ESIL expression.</p>
<p><var>bool</var> <code>r_anal_esil_run</code>(<var>REsil *esil</var>, <var>ut64 addr</var>, <var>const char *str</var>, <var>int len</var>, <var>REsilInterrupt *intr</var>, <var>int *paddr</var>)</p>
<p>Runs ESIL emulation starting from the given address.</p>
<p><var>RAnalEsilCFG *</var> <code>r_anal_esil_cfg_expr</code>(<var>RAnalEsilCFG *cfg</var>, <var>RAnal *anal</var>, <var>ut64 off</var>, <var>char *expr</var>)</p>
<p>Builds a control flow graph from an ESIL expression.</p> <h2>TYPES</h2>
<p>Type and base-type helpers are used by the type parser and by UI commands to store and query type information for variables and globals. Use `r_anal_type_new` and the type lookup helpers when importing or constructing type metadata.</p>
<p><var>RAnalType *</var> <code>r_anal_type_new</code>(<var>void</var>)</p>
<p>Creates a new type structure.</p>
<p><var>RAnalBaseType *</var> <code>r_anal_get_base_type</code>(<var>RAnal *anal</var>, <var>const char *name</var>)</p>
<p>Retrieves a base type by name.</p> <h2>CLASSES</h2>
<p>Class and method APIs are used to model OO constructs and method dispatch when available from type information or debug info. They are typically used together with the type system to provide richer decompilation results.</p>
<p><var>void</var> <code>r_anal_class_create</code>(<var>RAnal *anal</var>, <var>const char *name</var>)</p>
<p>Creates a new class in the analysis context.</p>
<p><var>RAnalClassErr</var> <code>r_anal_class_method_set</code>(<var>RAnal *anal</var>, <var>const char *class_name</var>, <var>RAnalMethod *meth</var>)</p>
<p>Adds a method to a class.</p> <h2>GLOBALS</h2>
<p>Global variable helpers let analysis record statically allocated symbols with types and names. The core loader sets globals when parsing symbol tables or relocations so UI and analysis code can resolve references to static data.</p>
<p><var>bool</var> <code>r_anal_global_add</code>(<var>RAnal *anal</var>, <var>ut64 addr</var>, <var>const char *type_name</var>, <var>const char *name</var>)</p>
<p>Adds a global variable at the specified address.</p> <h2>EXAMPLES</h2>
<p>The following snippets illustrate common, practical patterns found in `libr/core`. They show how to initialize an analysis context, perform per-instruction analysis with `r_anal_op`, register or lookup functions, record cross-references and metadata, and how ESIL is used via the `r_esil` API (ESIL itself lives in `libr/esil`).</p> <pre>/* Initialization / core-style setup */
RAnal *anal = r_anal_new ();
/* select architecture plugin (e.g. &quot;x86&quot;, &quot;arm&quot;) and bitness */
r_anal_use (anal, &quot;x86&quot;);
r_anal_set_bits (anal, 64);
/* optionally bind callbacks or a host object (core sets a user pointer) */
r_anal_set_user_ptr (anal, core);
r_anal_bind (anal, &amp;core-&gt;rasm-&gt;analb);</pre> <pre>/* Analyze a single instruction (typical loop uses r_anal_op repeatedly) */
unsigned char buf[64];
RAnalOp op;
r_anal_op_init (&amp;op);
int n = anal-&gt;iob.read_at (anal-&gt;iob.io, 0x1000, buf, sizeof (buf));
if (n &gt; 0 &amp;&amp; r_anal_op (anal, &amp;op, 0x1000, buf, n, R_ANAL_OP_MASK_BASIC) &gt; 0) {
    /* inspect op.size, op.type, op.jump, op.fail, op.mnemonic, op.esil, ... */
}
r_anal_op_fini (&amp;op);</pre> <pre>/* Register (declare) a function vs. finding a function that contains an address */
RAnalFunction *decl = r_anal_create_function (anal, &quot;sym_main&quot;, 0x401000,
    R_ANAL_FCN_TYPE_SYM, NULL); /* registers a function entry (not a full recover) */

RAnalFunction *f = r_anal_get_fcn_in (anal, 0x401123, 0); /* lookup containing function */</pre> <pre>/* Walk a function range, record xrefs discovered while decoding instructions */
RAnalOp aop;
r_anal_op_init (&amp;aop);
for (ut64 pc = f-&gt;addr; pc &lt; r_anal_function_max_addr (f); pc += aop.size) {
    int len = anal-&gt;iob.read_at (anal-&gt;iob.io, pc, buf, sizeof (buf));
    if (r_anal_op (anal, &amp;aop, pc, buf, len, R_ANAL_OP_MASK_BASIC) &lt; 1) {
        break;
    }
    if (aop.jump != UT64_MAX) {
        r_anal_xrefs_set (anal, pc, aop.jump, R_ANAL_REF_TYPE_CALL);
    }
}
r_anal_op_fini (&amp;aop);</pre> <pre>/* Set a local variable for a function and add a comment metadata entry */
r_anal_function_set_var (f, -8, 'b', &quot;int&quot;, 4, false, &quot;local_var&quot;);
r_meta_set (anal, R_META_TYPE_COMMENT, f-&gt;addr, 0, &quot;Recovered function entry&quot;);</pre> <pre>/* ESIL usage: ESIL emulation/parsing is provided by libr/esil; r_anal exposes an
 * `esil` instance on the analyzer but evaluation uses r_esil_* helpers. */
/* Example: parse an ESIL expression into the ESIL VM attached to the analyzer */
/* r_esil_parse (anal-&gt;esil, &quot;rax,8,+,rbx,=&quot;); */</pre> <h2>SEE ALSO</h2>
<p>r_core(3), r_bin(3), r_esil(3), r_arch(3)</p>
