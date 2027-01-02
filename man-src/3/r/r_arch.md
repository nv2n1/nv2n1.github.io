---
title: "r_arch(3)"
name: "r_arch"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_arch/"
description: "r_arch – Architecture abstraction library for radare2"
---

<p><code>r_arch</code> – Architecture abstraction library for radare2</p> <h2>SYNOPSIS</h2>
<p>The primary functions and types provided by the r_arch API are used to select architecture plugins, configure decoding/encoding behaviour and create per-plugin sessions for advanced callbacks (for example to fetch register profiles or run ESIL hooks). Use `r_arch_config_new` to create a configuration and `r_arch_use` to activate an architecture plugin.</p><pre><code>#include &lt;r_arch.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>r_arch implements a thin, stable interface that core consumers (such as `libr/core` and `libr/anal`) use to perform disassembly, assembly and to access plugin-specific capabilities. The API exposes helpers to query plugin limits (e.g. maximum opcode size), run the generic decode/encode paths and to wrap plugin sessions when direct access to plugin callbacks is required.</p>
<p>Key concepts and why they matter in practice:</p>
<ul> <li>`RArch` — holds available arch plugins and an active session; most clients keep a single `RArch` per `RCore` or `RAnal` instance so the arch state (current plugin, esil, reg profile) is shared.</li> <li>`RArchConfig` — describes desired architecture parameters (name, bits, endianness, syntax). Set this before calling `r_arch_use` so the right plugin variant is selected.</li> <li>`RAnalOp` — the container for decoded instruction information. Decoders fill `op.size`, `op.mnemonic`, `op.esil` and other fields depending on the decode mask. Consumers such as the ESIL executor rely on `op.esil` to obtain instruction semantics.</li> <li>`RArchSession` — per-plugin state allowing callers to directly invoke plugin callbacks (for example, `plugin-&gt;regs` to obtain a register profile). Use a session when you need functionality not exposed by the generic decode/encode wrappers.</li>
</ul> <h2>INITIALIZATION</h2>
<p>Before decoding or encoding, create an `RArch` instance and configure the plugin you want to use. The configuration controls bits, syntax and other plugin-specific options. Pp <var>RArch *</var> <code>r_arch_new</code>(<var>void</var>)</p>
<p><var>RArchConfig *</var> <code>r_arch_config_new</code>(<var>void</var>)</p>
<p><var>void</var> <code>r_arch_config_free</code>(<var>RArchConfig *cfg</var>)</p>
<p><var>bool</var> <code>r_arch_use</code>(<var>RArch *arch</var>, <var>RArchConfig *config</var>, <var>const char *name</var>)</p>
<p><var>void</var> <code>r_arch_free</code>(<var>RArch *arch</var>)</p>
<p>Typical initialization steps used across core components:</p>
<ul> <li>Create an arch object with `r_arch_new` and a configuration with `r_arch_config_new`.</li> <li>Set desired options (`cfg-&gt;arch`, `cfg-&gt;bits`, `cfg-&gt;endian`, `cfg-&gt;syntax`) and call `r_arch_use (arch, cfg, name)` to activate the plugin.</li> <li>Query plugin capabilities via `r_arch_info` (for example `R_ARCH_INFO_MAXOP_SIZE`), or create an `RArchSession` with `r_arch_session` when you need plugin callbacks, such as `regs()`.</li>
</ul>
<p>Example (typical init):</p> <pre>RArch *arch = r_arch_new();
RArchConfig *cfg = r_arch_config_new();
strcpy (cfg-&gt;arch, &quot;x86&quot;);
cfg-&gt;bits = 64;
cfg-&gt;syntax = R_ARCH_SYNTAX_INTEL;
if (!r_arch_use (arch, cfg, &quot;x86&quot;)) {
    // handle error: requested plugin not available
}
// later
r_arch_config_free (cfg);
// r_arch_free (arch) when done</pre> <h2>DECODING (DISASSEMBLING)</h2>
<p>Decoding converts raw bytes to a populated `RAnalOp`. The API supports masks to control what information the plugin should fill — for example basic fields, ESIL semantics or value operands. Real-world clients first query the plugin for its maximum opcode length so they read enough bytes from IO. Pp <var>int</var> <code>r_arch_info</code>(<var>RArch *arch</var>, <var>int query</var>)</p>
<p><var>bool</var> <code>r_arch_decode</code>(<var>RArch *a</var>, <var>RAnalOp *op</var>, <var>RArchDecodeMask mask</var>)</p>
<p><var>void</var> <code>r_anal_op_init</code>(<var>RAnalOp *op</var>)</p>
<p><var>bool</var> <code>r_anal_op_set_bytes</code>(<var>RAnalOp *op</var>, <var>ut64 addr</var>, <var>const ut8 *data</var>, <var>int size</var>)</p>
<p><var>void</var> <code>r_anal_op_fini</code>(<var>RAnalOp *op</var>)</p>
<p>Practical sequence used in `r_core_esil_single_step`:</p>
<ul> <li>Query maximum opcode size: `r_arch_info (arch, R_ARCH_INFO_MAXOP_SIZE)`.</li> <li>Read up to `max_op_size` bytes from the IO layer into a buffer.</li> <li>Initialize and populate an `RAnalOp` with `r_anal_op_init` and `r_anal_op_set_bytes`.</li> <li>Call `r_arch_decode (arch, &amp;op, mask)` with masks such as `R_ARCH_OP_MASK_BASIC | R_ARCH_OP_MASK_ESIL` to obtain decoding and ESIL semantics.</li> <li>On success inspect `op.size`, `op.esil`, `op.mnemonic` and other fields and clean up with `r_anal_op_fini`.</li>
</ul>
<p>Minimal decode example (pattern taken from `r_core_esil_single_step`):</p> <pre>int max_op = r_arch_info (arch, R_ARCH_INFO_MAXOP_SIZE);
if (max_op &lt; 1) { max_op = 32; }
ut8 buf[64];
if (!r_io_read_at (io, pc, buf, max_op)) {
    // read failure
}
RAnalOp op;
r_anal_op_init (&amp;op);
r_anal_op_set_bytes (&amp;op, pc, buf, max_op);
if (!r_arch_decode (arch, &amp;op, R_ARCH_OP_MASK_BASIC | R_ARCH_OP_MASK_ESIL)) {
    r_anal_op_fini (&amp;op);
    // decode failed
}
// use op.size, op.esil, op.mnemonic ...
r_anal_op_fini (&amp;op);</pre> <p>Notes and gotchas:</p>
<ul> <li>Always ensure you read at least `R_ARCH_INFO_MAXOP_SIZE` bytes (or a safe fallback) before calling `r_arch_decode`; plugins may require several bytes to decide instruction length.</li> <li>Check `op.size` and `op.type` after decoding. The core implementation uses hints (`r_anal_hint_get`) to override `op.size` or `op.esil` when available.</li> <li>When decoding for emulation (ESIL) prefer to request ESIL with the `R_ARCH_OP_MASK_ESIL` mask so the plugin fills `op.esil` with the instruction semantics.</li>
</ul> <h2>ENCODING (ASSEMBLING)</h2>
<p>Encoding converts textual mnemonics to machine code and populates the `RAnalOp` bytes. The common workflow in `libr/anal` (see `r_anal_opasm`) first tries the encoder callback provided by the active plugin/session and falls back to other encoders when necessary. Pp <var>bool</var> <code>r_arch_encode</code>(<var>RArch *a</var>, <var>RAnalOp *op</var>, <var>RArchEncodeMask mask</var>)</p>
<p><var>RAnalOp *</var> <code>r_anal_op_new</code>(<var>void</var>)</p>
<p><var>void</var> <code>r_anal_op_free</code>(<var>void *op</var>)</p>
<p><var>bool</var> <code>r_anal_op_set_mnemonic</code>(<var>RAnalOp *op</var>, <var>ut64 addr</var>, <var>const char *s</var>)</p>
<p>Key points:</p>
<ul> <li>Prepare an `RAnalOp` with the mnemonic (for example using `r_anal_op_set_mnemonic`) and call `r_arch_encode` to attempt encoding.</li> <li>If the plugin cannot encode the instruction, query `r_arch_info` for fallback sizes: `R_ARCH_INFO_INVOP_SIZE` (size of an invalid instruction placeholder) or `R_ARCH_INFO_CODE_ALIGN` to choose a reasonable number of bytes to reserve.</li>
</ul>
<p>Encoding example (conceptual):</p> <pre>RAnalOp *op = r_anal_op_new ();
r_anal_op_set_mnemonic (op, 0, &quot;mov rax, 42&quot;);
if (r_arch_encode (arch, op, 0)) {
    // op-&gt;bytes and op-&gt;size now contain encoded data
} else {
    int sz = r_arch_info (arch, R_ARCH_INFO_INVOP_SIZE);
    if (sz &lt; 1) sz = r_arch_info (arch, R_ARCH_INFO_CODE_ALIGN);
    if (sz &lt; 1) sz = 1;
    // reserve `sz` bytes as fallback
}
r_anal_op_free (op);</pre> <h2>SESSIONS</h2>
<p>When you need direct access to plugin callbacks (for example to obtain a register profile string or to use plugin-specific preludes), create a session with `r_arch_session`. Sessions wrap a `RArchPlugin` and expose `session-&gt;plugin` which contains callbacks such as `regs()` or `esilcb()`. Pp <var>RArchSession *</var> <code>r_arch_session</code>(<var>RArch *arch</var>, <var>RArchConfig *cfg</var>, <var>RArchPlugin *ap</var>)</p>
<p><var>int</var> <code>r_arch_session_info</code>(<var>RArchSession *as</var>, <var>int q</var>)</p>
<p><var>RList *</var> <code>r_arch_session_preludes</code>(<var>RArchSession *as</var>)</p>
<p>Real usage example from `r_core_esil_load_arch`:</p> <pre>// after activating arch and creating core-&gt;anal-&gt;arch-&gt;session
char *rp = core-&gt;anal-&gt;arch-&gt;session-&gt;plugin-&gt;regs (core-&gt;anal-&gt;arch-&gt;session);
if (rp) {
    r_reg_set_profile_string (core-&gt;esil.reg, rp);
    free (rp);
}
// the plugin may also register ESIL callbacks via session-&gt;plugin-&gt;esilcb</pre> <p>Other session helpers:</p>
<ul> <li>`r_arch_session_info(session, q)` — query plugin-specific values.</li> <li>`r_arch_session_preludes(session)` — obtain RList of preludes injected by plugins (used by disassemblers/emitters to add prologue code, etc.).</li>
</ul> <h2>CONFIGURATION</h2>
<p>`RArchConfig` and its helpers let you specify architecture attributes before loading a plugin. Use `r_arch_config_set_bits`, `r_arch_config_set_cpu` and `r_arch_config_set_syntax` to set common options. Plugins can read these fields when `r_arch_use` is called to select appropriate variants. Pp <var>bool</var> <code>r_arch_config_set_bits</code>(<var>RArchConfig *c</var>, <var>int bits</var>)</p>
<p><var>void</var> <code>r_arch_config_set_cpu</code>(<var>RArchConfig *config</var>, <var>const char *cpu</var>)</p>
<p><var>bool</var> <code>r_arch_config_set_syntax</code>(<var>RArchConfig *config</var>, <var>int syntax</var>)</p>
<p><var>RArchConfig *</var> <code>r_arch_config_new</code>(<var>void</var>)</p>
<p><var>void</var> <code>r_arch_config_free</code>(<var>RArchConfig *cfg</var>)</p>
<p>Example: set CPU and syntax before calling `r_arch_use`:</p> <pre>r_arch_config_set_bits(cfg, 32);
r_arch_config_set_cpu(cfg, &quot;cortex-a53&quot;);
r_arch_config_set_syntax(cfg, R_ARCH_SYNTAX_ATT);
r_arch_use(arch, cfg, NULL);</pre> <h2>ARCHITECTURES</h2>
<p>The architecture plugins are located under `libr/arch/p/*` and provide implementations for decoders/encoders and ESIL callbacks. `r_arch_find` and `r_arch_use` select and activate a plugin by name (plugins often use short names such as `x86`, `arm`, `mips`).</p>
<p>To discover which plugins were built inspect the `libr/arch/p` directory or call `r_arch_platform_list` at runtime.</p> <h2>SYNTAX MODES</h2>
<p>Some plugins support multiple syntax modes (for x86 this is commonly Intel or AT&amp;T). The syntax influences disassembly formatting and sometimes encoding. Set `cfg-&gt;syntax` with `r_arch_config_set_syntax` before calling `r_arch_use`.</p>
<p>Common syntax constants are `R_ARCH_SYNTAX_INTEL`, `R_ARCH_SYNTAX_ATT` and `R_ARCH_SYNTAX_MASM`. Use `R_ARCH_SYNTAX_REGNUM` to request register numbers instead of names when supported.</p> <h2>EXAMPLES</h2>
<p>Below are practical snippets adapted from core components to show how decoding, ESIL integration and session usage combine to solve real tasks.</p>
<p>Example 1 — ESIL single-step (short sequence based on `r_core_esil_single_step`):</p> <pre>// 1. get max opcode size
int max_op = r_arch_info (arch, R_ARCH_INFO_MAXOP_SIZE);
if (max_op &lt; 1) { max_op = 32; }
// 2. read bytes from IO
ut8 buf[64];
if (!r_io_read_at (io, pc, buf, max_op)) { /* read error */ }
// 3. decode requesting ESIL
RAnalOp op; r_anal_op_init (&amp;op);
r_anal_op_set_bytes (&amp;op, pc, buf, max_op);
if (!r_arch_decode (arch, &amp;op, R_ARCH_OP_MASK_BASIC | R_ARCH_OP_MASK_ESIL)) {
    r_anal_op_fini (&amp;op);
    // decode failed or unknown instruction
}
// 4. check op.size and apply hints if needed (core uses r_anal_hint_get)
if (op.size &lt; 1 || op.type == R_ANAL_OP_TYPE_ILL) { /* trap handling */ }
// 5. run ESIL expression (op.esil) in the REsil context
char *esil_expr = r_strbuf_drain_nofree (&amp;op.esil);
// r_esil_parse(core_esil, esil_expr);
free (esil_expr);
r_anal_op_fini (&amp;op);</pre> <p>Example 2 — load architecture register profile into core ESIL (from `r_core_esil_load_arch`):</p> <pre>// after arch/plugin/session are initialized
if (core-&gt;anal-&gt;arch-&gt;session &amp;&amp; core-&gt;anal-&gt;arch-&gt;session-&gt;plugin &amp;&amp;
    core-&gt;anal-&gt;arch-&gt;session-&gt;plugin-&gt;regs) {
    char *reg_profile = core-&gt;anal-&gt;arch-&gt;session-&gt;plugin-&gt;regs (
        core-&gt;anal-&gt;arch-&gt;session);
    if (reg_profile) {
        r_reg_set_profile_string (core-&gt;esil.reg, reg_profile);
        free (reg_profile);
    }
}</pre> <h2>SEE ALSO</h2>
<p>r_anal(3), r_asm(3), r_core(3)</p>
