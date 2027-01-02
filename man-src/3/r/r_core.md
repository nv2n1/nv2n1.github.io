---
title: "r_core(3)"
name: "r_core"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_core/"
description: "r_core – Radare2 Core Library API"
---

<p><code>r_core</code> – Radare2 Core Library API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_core.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_core</code> library provides the central functionality of radare2 and exposes it to programs and bindings. It integrates subsystems such as binary parsing, disassembly, analysis, emulation (ESIL), debugging, and interactive UI control. Callers use `RCore` to drive radare2 workflows: open a binary, run analyses, query information, and programmatically manipulate the project state.</p>
<p>Important points for embedding and scripting:</p>
<ul> <li><code>RCore</code> is the single structure containing the state (io, bin, anal, debug, flags, etc.). Treat it as the main entrypoint for the API.</li> <li>Commands are the primary high-level control mechanism; use `r_core_cmd`/`r_core_cmd_str` to invoke existing r2 semantics from code.</li> <li>Many APIs return heap-allocated strings (for example `r_core_cmd_str`); the caller is responsible for freeing them.</li> <li>Analysis functions (`r_core_anal_fcn`, `r_core_anal_op`) populate internal structures that power higher-level operations (`pdf`, `af`, crossrefs). Run analysis before relying on function graphs.</li> <li>Seeking (`r_core_seek`) changes the current offset for subsequent commands; prefer absolute seeks for deterministic behavior in scripts.</li>
</ul> <h2>INITIALIZATION</h2>
<p><var>RCore *</var> <code>r_core_new</code>(<var>void</var>)</p>
<p>Allocate and initialize a fresh `RCore` instance with its subsystems (io, bin, anal, dbg, flags, etc.). The returned pointer is owned by the caller and must be freed with `r_core_free`. <var>void</var> <code>r_core_free</code>(<var>RCore *core</var>)</p>
<p>Free an `RCore` instance and all associated resources. After calling this, the core pointer must not be used. <var>bool</var> <code>r_core_init</code>(<var>RCore *core</var>)</p>
<p>Perform additional initialization on an existing `RCore` object. Most users call `r_core_new ()` which performs internal initialization already, but this is useful when embedding or recreating a core structure.</p> <h2>COMMAND EXECUTION</h2>
<p><var>int</var> <code>r_core_cmd</code>(<var>RCore *core</var>, <var>const char *cmd</var>, <var>bool log</var>)</p>
<p>Execute a textual radare2 command. This is the primary way to drive functionality from host programs: opening files (`o`), running analysis (`aaa`), printing (`pd`, `px`), and manipulating flags. `log` controls whether the executed command is recorded in the core's history/log. <var>char *</var> <code>r_core_cmd_str</code>(<var>RCore *core</var>, <var>const char *cmd</var>)</p>
<p>Execute a command and return its output as a newly allocated string. The caller is responsible for freeing the returned pointer (e.g., with `free ()`). This function is heavily used by language bindings and scripts that need to capture command output. <var>int</var> <code>r_core_cmdf</code>(<var>RCore *core</var>, <var>const char *fmt</var>, <var>...</var>)</p>
<p>Format and execute a command (convenience wrapper). Useful to build commands with addresses or sizes without manual string handling. <var>int</var> <code>r_core_cmd0</code>(<var>RCore *core</var>, <var>const char *cmd</var>)</p>
<p>Execute a command without recording it in the log or history. Use for internal operations or when performance matters.</p> <h2>SEEKING</h2>
<p><var>bool</var> <code>r_core_seek</code>(<var>RCore *core</var>, <var>ut64 addr</var>, <var>bool rb</var>)</p>
<p>Set the core's current offset to `addr`. Seeking affects subsequent commands that use the current address (for example `pd` or `px`). `rb` indicates whether the core should attempt to read bytes at the destination to validate the seek. <var>bool</var> <code>r_core_seek_delta</code>(<var>RCore *core</var>, <var>st64 addr</var>)</p>
<p>Move the current offset by a signed delta relative to the current position. Useful for short relative moves in scripts. <var>void</var> <code>r_core_seek_previous</code>(<var>RCore *core</var>, <var>const char *type</var>)</p>
<p>Seek to the previous item of a given `type` (for example a previous function or basic block). Useful to implement backwards navigation in tools that iterate over analysis results.</p> <h2>ANALYSIS</h2>
<p><var>RAnalOp *</var> <code>r_core_anal_op</code>(<var>RCore *core</var>, <var>ut64 addr</var>, <var>int mask</var>)</p>
<p>Analyze a single instruction at `addr` and return an `RAnalOp *` describing it. The returned `RAnalOp *` is owned by the caller and must be freed with `r_anal_op_free ()`. This API is ideal when you need structured, per-instruction information without running whole-function analysis. <var>bool</var> <code>r_core_anal_fcn</code>(<var>RCore *core</var>, <var>ut64 at</var>, <var>ut64 from</var>, <var>int reftype</var>, <var>int depth</var>)</p>
<p>Perform function-level analysis starting at address `at`. This populates internal function graphs, basic blocks and cross-references and is typically followed by printing functions (`pdf`) or running decompiler stages. <var>void</var> <code>r_core_anal_esil</code>(<var>RCore *core</var>, <var>const char *str</var>, <var>const char *addr</var>)</p>
<p>Evaluate an ESIL expression or code snippet. ESIL is radare2's emulation language; this function helps run small fragments or boot the ESIL VM for scripted emulation. <var>int</var> <code>r_core_esil_step</code>(<var>RCore *core</var>, <var>ut64 until_addr</var>, <var>const char *until_expr</var>, <var>ut64 *prev_addr</var>, <var>bool stepOver</var>)</p>
<p>Step the ESIL VM until an address or condition is met. Useful to implement single-stepping or conditional traces programmatically.</p> <h2>DISASSEMBLY</h2>
<p><var>int</var> <code>r_core_print_disasm</code>(<var>RCore *core</var>, <var>ut64 addr</var>, <var>ut8 *buf</var>, <var>int len</var>, <var>int count</var>, <var>enum r_pdu_condition_t pdu_condition_type</var>, <var>const void *pdu_condition</var>, <var>bool count_bytes</var>, <var>bool json</var>, <var>PJ *pj</var>, <var>RAnalFunction *pdf</var>)</p>
<p>Format and print disassembly for a buffer or address range. High-level commands (`pd`, `pdf`) are implemented using this API; call it when you need controlled, fast formatting and optionally JSON output via `PJ`. <var>char *</var> <code>r_core_disassemble_instr</code>(<var>RCore *core</var>, <var>ut64 addr</var>, <var>int l</var>)</p>
<p>Return a heap-allocated string containing the disassembly of a single instruction at `addr`. Caller must free it. <var>char *</var> <code>r_core_disassemble_bytes</code>(<var>RCore *core</var>, <var>ut64 addr</var>, <var>int b</var>)</p>
<p>Disassemble `b` bytes starting at `addr` and return the output as a newly allocated string.</p> <h2>BINARY OPERATIONS</h2>
<p><var>bool</var> <code>r_core_bin_load</code>(<var>RCore *core</var>, <var>const char *file</var>, <var>ut64 baseaddr</var>)</p>
<p>Load a binary into the core for analysis. `file` accepts normal file paths and special providers used in tests (for example `malloc://SIZE` to create an in-memory file). After loading, analysis and printing commands operate on the loaded binary. <var>bool</var> <code>r_core_bin_info</code>(<var>RCore *core</var>, <var>int action</var>, <var>PJ *pj</var>, <var>int mode</var>, <var>int va</var>, <var>RCoreBinFilter *filter</var>, <var>const char *chksum</var>)</p>
<p>Retrieve structured information about the currently loaded binary (sections, symbols, checksums). Use the `PJ` parameter for JSON formatted output. <var>bool</var> <code>r_core_bin_set_cur</code>(<var>RCore *core</var>, <var>RBinFile *binfile</var>)</p>
<p>Set the `RBinFile` used as current. Useful when the caller manages multiple binaries or wants to switch the active `RBinFile` without reloading from disk.</p> <h2>VISUAL MODE</h2>
<p><var>void</var> <code>r_core_visual</code>(<var>RCore *core</var>, <var>const char *input</var>)</p>
<p>Enter the interactive visual mode driven by `RCore`. Frontends can call this to open the TUI and optionally feed initial key events or commands via `input`. <var>int</var> <code>r_core_visual_refs</code>(<var>RCore *core</var>, <var>bool xref</var>, <var>bool fcnInsteadOfAddr</var>)</p>
<p>Show cross-references inside the visual UI. Parameters control whether to show XREFs and whether to present functions instead of raw addresses. <var>bool</var> <code>r_core_visual_hud</code>(<var>RCore *core</var>)</p>
<p>Display or toggle the heads-up display (HUD) that shows contextual information in visual mode.</p> <h2>PROJECT MANAGEMENT</h2>
<p><var>bool</var> <code>r_core_project_open</code>(<var>RCore *core</var>, <var>const char *file</var>)</p>
<p>Open and restore a previously saved `.r2` project. Projects replay seeks, flags and other persistent state so you can continue work without re-running expensive analyses. <var>bool</var> <code>r_core_project_save</code>(<var>RCore *core</var>, <var>const char *file</var>)</p>
<p>Save the current session to `file`. After a successful save you can restore it later with `r_core_project_open`. <var>int</var> <code>r_core_project_list</code>(<var>RCore *core</var>, <var>int mode</var>)</p>
<p>List available projects. This is handy for UIs exposing multiple saved sessions.</p> <h2>UNDO SYSTEM</h2>
<p><var>void</var> <code>r_core_undo_push</code>(<var>RCore *core</var>, <var>RCoreUndo *cu</var>)</p>
<p>Push an undo record representing a reversible change. Frontends and scripts can use this to implement undo/redo flows for user actions. <var>void</var> <code>r_core_undo_pop</code>(<var>RCore *core</var>)</p>
<p>Revert the last undo entry recorded in the core. Restores previous state (flags, bytes, metadata) as captured in the undo record. <var>void</var> <code>r_core_undo_print</code>(<var>RCore *core</var>, <var>int mode</var>, <var>RCoreUndoCondition *cond</var>)</p>
<p>Print or query the undo history for display or automated rollback.</p> <h2>SEARCH</h2>
<p><var>int</var> <code>r_core_search_cb</code>(<var>RCore *core</var>, <var>ut64 from</var>, <var>ut64 to</var>, <var>RCoreSearchCallback cb</var>)</p>
<p>Run a custom search between `from` and `to`, invoking the callback for each hit. This low-level API gives full control over match handling and early termination. <var>int</var> <code>r_core_search_preludes</code>(<var>RCore *core</var>, <var>bool log</var>)</p>
<p>Scan for common function preludes and heuristics to bootstrap function discovery in stripped binaries. Often used before calling `r_core_anal_fcn` or printing results.</p> <h2>EXAMPLES</h2>
<p>The examples below illustrate common real-world patterns found in the tree: capturing command output, using in-memory files in tests/fuzzers and combining seeking with single-instruction analysis.</p> <pre>/* Example 1: open, analyze and capture disassembly */
RCore *core = r_core_new();
r_core_cmd(core, &quot;o /bin/ls&quot;, false);  /* open file */
r_core_cmd(core, &quot;aaa&quot;, false);        /* run full analysis */
char *out = r_core_cmd_str(core, &quot;pd 10&quot;); /* capture output */
printf(&quot;%s0, out);
free(out);                                /* must free returned string */
r_core_free(core);

/* Example 2: in-memory file used by fuzz tests (test/fuzz/fuzz_ia.c) */
RCore *r = r_core_new();
/* create an anonymous in-memory file of Size bytes */
r_core_cmdf (r, &quot;o malloc://%zu&quot;, (size_t)4096);
/* write data into r-&gt;io using r_io_write_at (test code) */
r_core_cmd0 (r, &quot;oba 0&quot;);  /* avoid history */
r_core_cmd0 (r, &quot;ia&quot;);     /* run instruction analysis */
r_core_free (r);

/* Example 3: seek + single-instruction analysis */
RCore *c2 = r_core_new();
/* load binary first via r_core_cmd or r_core_bin_load */
r_core_seek(c2, 0x1000, true);
RAnalOp *op = r_core_anal_op(c2, 0x1000, R_ANAL_OP_MASK_BASIC);
if (op) {
    printf(&quot;Mnemonic: %s0, op-&gt;mnemonic);
    r_anal_op_free(op);
}
r_core_free(c2);</pre> <h2>SEE ALSO</h2>
<p>r_anal(3), r_bin(3), r_cons(3), r_flag(3), r_io(3)</p> <h2>AUTHORS</h2>
<p>The radare2 project team.</p>
