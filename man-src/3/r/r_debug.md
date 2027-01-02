---
title: "r_debug(3)"
name: "r_debug"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_debug/"
description: "r_debug – radare2 debugger library"
---

<p><code>r_debug</code> – radare2 debugger library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_debug.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_debug</code> library provides debugging capabilities for radare2, supporting process attachment, stepping, breakpoints, register manipulation, memory inspection, and various debugging operations across different platforms and architectures.</p>
<p>The core structure is <var>RDebug</var>, which manages debugger state, plugins, breakpoints, registers, and process information.</p> <h2>INITIALIZATION</h2>
<p><var>RDebug *</var> <code>r_debug_new</code>(<var>int hard</var>)</p>
<p>Creates and returns a new debugger context. Use this as the first step when writing code that drives the debugger programmatically. The optional `hard` parameter enables hardware-specific debugging features (when available) such as hardware breakpoints. Typical usage is to create the context with `r_debug_new ()`, configure the `RDebug` fields (for example setting the core pointer or event hooks), then call `r_debug_start ()` or `r_debug_attach ()` to begin debugging.</p>
<p>Always free the returned object with `r_debug_free ()` once debugging is finished to avoid leaking resources.</p>
<p><var>void</var> <code>r_debug_free</code>(<var>RDebug *dbg</var>)</p>
<p>Frees all resources associated with the debugger context and its substructures. After calling this function the `RDebug *` must not be used. Typical pattern:</p> <pre>RDebug *dbg = r_debug_new (0);
// configure dbg-&gt;coreb.core, dbg-&gt;anal, etc.
// attach or start target
// debug loop
r_debug_free (dbg);</pre> <h2>PROCESS CONTROL</h2>
<p><var>bool</var> <code>r_debug_attach</code>(<var>RDebug *dbg</var>, <var>int pid</var>)</p>
<p>Attach to an existing process and prepare the internal plugin and IO callbacks for controlling the target. After a successful attach you usually call `r_debug_reg_sync (dbg, R_REG_TYPE_GPR, false)` to populate register state and `r_debug_bp_update (dbg)` if breakpoints need to be resolved against symbol expressions. When attaching to remote backends the plugin selected (the `dbg-&gt;current-&gt;plugin`) determines the behaviour of `r_debug_attach ()` and subsequent I/O.</p>
<p><var>bool</var> <code>r_debug_detach</code>(<var>RDebug *dbg</var>, <var>int pid</var>)</p>
<p>Detach the debugger from the target process. Use this when you want to leave the debuggee running under its own control. After detaching you may still call `r_debug_info ()` to read cached information, but most control functions will no longer be available.</p>
<p><var>bool</var> <code>r_debug_start</code>(<var>RDebug *dbg</var>, <var>const char *cmd</var>)</p>
<p>Start and spawn a new process for debugging with the given command. This sets up the debugging plugin's process creation flow (for example using `fork/exec` on native backends or a remote protocol for remote backends). After `r_debug_start ()` the usual flow is to call `r_debug_wait ()` to observe the initial stop event, then set breakpoints and continue.</p> <h2>EXECUTION CONTROL</h2>
<p><var>int</var> <code>r_debug_step</code>(<var>RDebug *dbg</var>, <var>int steps</var>)</p>
<p>Perform one or more single instruction steps on the selected thread. Use `r_debug_step ()` for instruction-level stepping. For higher-level stepping that steps over function calls use `r_debug_step_over ()`. If you need to execute until a given address use `r_debug_continue_until ()`.</p>
<p>When stepping after hitting a software breakpoint, the library handles the &quot;recoil&quot; process (clearing the breakpoint, stepping once, restoring the breakpoint). Callers do not normally need to implement recoiling themselves but should be aware that `r_debug_step ()` may return a value less than requested when a breakpoint was involved.</p>
<p><var>int</var> <code>r_debug_step_over</code>(<var>RDebug *dbg</var>, <var>int steps</var>)</p>
<p>Step over function calls for `steps` instructions. This is useful when implementing source-level stepping or when the caller wants to skip stepping into library code.</p>
<p><var>int</var> <code>r_debug_continue</code>(<var>RDebug *dbg</var>)</p>
<p>Resume execution until the debuggee stops due to a breakpoint, signal or other event. Before calling `r_debug_continue ()` ensure that software breakpoints are properly restored by calling `r_debug_bp_update ()` if you modified breakpoint expressions, and sync registers if you modified them locally. For multi-threaded targets prefer using the `continue_all_threads` flag on `RDebug` when supported by the backend.</p>
<p><var>bool</var> <code>r_debug_continue_until</code>(<var>RDebug *dbg</var>, <var>ut64 addr</var>)</p>
<p>Resume execution and stop when the program counter reaches `addr`. This is convenient for implementing temporary range stepping: add a temporary breakpoint with `r_debug_bp_add ()` and then call `r_debug_continue ()`, or use `r_debug_continue_until ()` to avoid explicit breakpoint management when supported by the plugin.</p> <h2>WAITING AND REASONS</h2>
<p><var>RDebugReasonType</var> <code>r_debug_wait</code>(<var>RDebug *dbg</var>, <var>RBreakpointItem **bp</var>)</p>
<p>Block until the debuggee stops and return the reason (an `RDebugReasonType`). `r_debug_wait ()` is the canonical way to implement a debugging loop: call it after `r_debug_continue ()` or `r_debug_step ()` and inspect the returned reason via `r_debug_stop_reason ()` or by testing the return value. If `bp` is non-NULL and the stop reason involves a breakpoint, `*bp` will be set to the `RBreakpointItem *` that was hit.</p>
<p>Typical usage pattern:</p> <pre>r_debug_continue (dbg);
RBreakpointItem *bp = NULL;
RDebugReasonType why = r_debug_wait (dbg, &amp;bp);
if (why == R_DEBUG_REASON_BREAKPOINT &amp;&amp; bp) {
    // inspect registers and memory here
}</pre> <p><var>RDebugReasonType</var> <code>r_debug_stop_reason</code>(<var>RDebug *dbg</var>)</p>
<p>Return the last stop reason stored in `dbg-&gt;reason`. This is useful when you cannot block on `r_debug_wait ()` (for example when integrating with an event loop) and need to poll the current state.</p>
<p><var>const char *</var> <code>r_debug_reason_tostring</code>(<var>int type</var>)</p>
<p>Return a human-readable string for the given reason code. Useful for logging or user-facing messages when reporting why a debuggee stopped.</p> <h2>REGISTER MANAGEMENT</h2>
<p><var>bool</var> <code>r_debug_reg_sync</code>(<var>RDebug *dbg</var>, <var>int type</var>, <var>int write</var>)</p>
<p>Synchronize registers between the local `RReg` view and the debuggee. Call with `write == false` to read registers from the debuggee into the local `RReg` and with `write == true` to push local register values into the debuggee. Always call `r_debug_reg_sync (dbg, R_REG_TYPE_GPR, false)` after attaching to ensure that `r_debug_reg_get ()` returns meaningful values.</p>
<p><var>ut64</var> <code>r_debug_reg_get</code>(<var>RDebug *dbg</var>, <var>const char *name</var>)</p>
<p>Return the value of the register named `name` using the local `RReg` cache. This value is only as up-to-date as the last `r_debug_reg_sync ()`.</p>
<p><var>bool</var> <code>r_debug_reg_set</code>(<var>RDebug *dbg</var>, <var>const char *name</var>, <var>ut64 num</var>)</p>
<p>Set a register locally. After calling `r_debug_reg_set ()` call `r_debug_reg_sync (dbg, R_REG_TYPE_GPR, true)` to write the change to the debuggee. Common pattern: read PC with `r_debug_reg_get ()`, update a register, write back with `r_debug_reg_sync ()`, then `r_debug_continue ()`.</p>
<p><var>bool</var> <code>r_debug_reg_list</code>(<var>RDebug *dbg</var>, <var>int type</var>, <var>int size</var>, <var>PJ *pj</var>, <var>int rad</var>, <var>const char *use_color</var>)</p>
<p>Produce a formatted list of registers suitable for printing. Useful for implementing `info registers` style commands in front-ends.</p> <h2>BREAKPOINTS</h2>
<p><var>RBreakpointItem *</var> <code>r_debug_bp_add</code>(<var>RDebug *dbg</var>, <var>ut64 addr</var>, <var>int hw</var>, <var>bool watch</var>, <var>int rw</var>, <var>char *module</var>, <var>st64 m_delta</var>)</p>
<p>Add a breakpoint at `addr`. Use `hw` to request a hardware breakpoint when supported by the backend, `watch` to indicate a watchpoint and `rw` to specify read/write conditions for watchpoints. `module` and `m_delta` are used for module-relative expressions. After adding breakpoints call `r_debug_bp_update ()` to resolve expression-based breakpoints and make sure the plugin has the correct breakpoint list loaded.</p>
<p>The library distinguishes software and hardware breakpoints: software breakpoints are typically implemented by writing a trap instruction to the target process and therefore must be temporarily removed when the debugger needs to execute target code (for example when implementing recoil). Hardware breakpoints do not require patching memory but are usually limited in number.</p>
<p><var>void</var> <code>r_debug_bp_update</code>(<var>RDebug *dbg</var>)</p>
<p>Resolve breakpoint expressions and update the internal breakpoint addresses. Call this after adding breakpoints by name/expression. The implementation calls `r_bp_get_at ()` and `r_bp_restore ()` internally to manage software breakpoints; front-ends should not duplicate that logic.</p> <h2>MEMORY MANAGEMENT</h2>
<p><var>RList *</var> <code>r_debug_map_list_new</code>(<var>void</var>)</p>
<p>Create an empty list used to store memory map entries (the same format used by `r_debug_map_get ()`). Use this to enumerate memory regions when implementing memory listing or to build a synthetic map for analysis.</p>
<p><var>RDebugMap *</var> <code>r_debug_map_get</code>(<var>RDebug *dbg</var>, <var>ut64 addr</var>)</p>
<p>Return the `RDebugMap` corresponding to the memory region that contains `addr`. The returned map is owned by the `RDebug` internals; callers should not free it directly. Use `r_debug_map_protect ()` to change memory protections for writable patching or to make a region executable for `r_debug_execute ()`.</p>
<p><var>bool</var> <code>r_debug_map_protect</code>(<var>RDebug *dbg</var>, <var>ut64 addr</var>, <var>int size</var>, <var>int perms</var>)</p>
<p>Change memory protection for a region starting at `addr`. This is useful when you want to write code into the target and execute it (for example for trampolines). Many backends require cooperation with the plugin, and the call will fail if the underlying OS does not permit the kind of change requested.</p> <h2>PROCESS INFORMATION</h2>
<p><var>RDebugInfo *</var> <code>r_debug_info</code>(<var>RDebug *dbg</var>, <var>const char *arg</var>)</p>
<p>Query miscellaneous information about the debugged process, such as its current working directory, command line and executable path. Backends populate this structure from platform-specific sources; it is convenient for front-ends that need to show process metadata.</p>
<p><var>void</var> <code>r_debug_info_free</code>(<var>RDebugInfo *rdi</var>)</p>
<p>Free the `RDebugInfo` structure returned by `r_debug_info ()`.</p> <h2>THREADS AND PROCESSES</h2>
<p><var>RList *</var> <code>r_debug_pids</code>(<var>RDebug *dbg</var>, <var>int pid</var>)</p>
<p>Return a list of process/thread identifiers that the backend knows about. Use this to implement thread list UIs. Each list element is typically an `RDebugPid` or similar structure depending on the plugin.</p>
<p><var>bool</var> <code>r_debug_select</code>(<var>RDebug *dbg</var>, <var>int pid</var>, <var>int tid</var>)</p>
<p>Select a specific process and thread (if supported) for subsequent operations. After selecting a thread, calls like `r_debug_step ()` or `r_debug_reg_sync ()` operate on the selected thread. Remember to call `r_debug_reg_sync ()` after switching threads to refresh register state.</p> <h2>SIGNALS</h2>
<p><var>int</var> <code>r_debug_signal_send</code>(<var>RDebug *dbg</var>, <var>int num</var>)</p>
<p>Send the signal `num` to the debuggee. This can be used to emulate user actions such as `SIGINT` or to forward signals from a front-end.</p>
<p><var>int</var> <code>r_debug_signal_resolve</code>(<var>RDebug *dbg</var>, <var>const char *signame</var>)</p>
<p>Resolve a textual signal name like &quot;SIGINT&quot; to its numeric value.</p>
<p><var>const char *</var> <code>r_debug_signal_resolve_i</code>(<var>RDebug *dbg</var>, <var>int signum</var>)</p>
<p>Return the canonical name for `signum` (for example, `SIGSEGV`). Useful for logging and user messages.</p> <h2>TRACING</h2>
<p><var>RDebugTrace *</var> <code>r_debug_trace_new</code>(<var>void</var>)</p>
<p>Create and initialize a trace context used by the tracing facilities in the debugger. The trace APIs provide a way to record program execution history (PCs, memory snapshots) for later analysis.</p>
<p><var>void</var> <code>r_debug_trace_free</code>(<var>RDebugTrace *dbg</var>)</p>
<p>Free a trace context created with `r_debug_trace_new ()`.</p>
<p><var>RDebugTracepointItem *</var> <code>r_debug_trace_add</code>(<var>RDebug *dbg</var>, <var>ut64 addr</var>, <var>int size</var>)</p>
<p>Add a tracepoint at `addr`. When the tracepoint is hit the tracer may record state according to the trace configuration.</p> <h2>PLUGINS</h2>
<p><var>bool</var> <code>r_debug_plugin_add</code>(<var>RDebug *dbg</var>, <var>RDebugPlugin *plugin</var>)</p>
<p>Register a debugger plugin implementation with the `RDebug` instance. Plugins implement architecture/OS-specific behaviour such as process control, register IO and memory access. The built-in backends (native, gdb, etc.) are provided as plugins; front-ends can add custom plugins to support additional transports.</p>
<p><var>bool</var> <code>r_debug_plugin_remove</code>(<var>RDebug *dbg</var>, <var>RDebugPlugin *plugin</var>)</p>
<p>Unregister a previously added plugin. Removing the current plugin while debugging is not supported and will typically fail.</p> <h2>EXECUTION</h2>
<p><var>bool</var> <code>r_debug_execute</code>(<var>RDebug *dbg</var>, <var>const ut8 *buf</var>, <var>int len</var>, <var>ut64 *ret</var>, <var>bool restore</var>, <var>bool ignore_stack</var>)</p>
<p>Execute the machine code in `buf` of length `len` inside the debugged process and optionally return a value via `ret`. If `restore` is true the original memory contents and registers are restored after execution. The `ignore_stack` flag lets the plugin adjust stack-related safety checks when injecting code. This function is useful to evaluate small snippets in the target process for dynamic analysis or for implementing functions that need to run in the target context.</p> <h2>DEBUG REASONS</h2>
<p>The library defines various reasons why a debuggee might stop:</p>
<dl> 
<dt><code>R_DEBUG_REASON_BREAKPOINT</code></dt> 
<dd>Hit a breakpoint</dd> 
<dt><code>R_DEBUG_REASON_SIGNAL</code></dt> 
<dd>Received a signal</dd> 
<dt><code>R_DEBUG_REASON_STEP</code></dt> 
<dd>Completed a step</dd> 
<dt><code>R_DEBUG_REASON_SEGFAULT</code></dt> 
<dd>Segmentation fault</dd>
</dl> <h2>EXAMPLES</h2>
<p>The examples below show common real-world sequences found in radare2's front-ends and plugins. They assume a native backend but the same patterns apply to remote backends via their plugin implementations.</p>
<p>Minimal attach-and-continue loop:</p> <pre>RDebug *dbg = r_debug_new (0);
// attach and populate registers
if (!r_debug_attach (dbg, pid)) {
    // handle error
}
if (!r_debug_reg_sync (dbg, R_REG_TYPE_GPR, false)) {
    // cannot read registers
}
// set a breakpoint at a symbol or address
RBreakpointItem *bp = r_debug_bp_add (dbg, 0x400000, 0, false, 0, NULL, 0);
r_debug_bp_update (dbg);
// resume and wait for events
r_debug_continue (dbg);
RBreakpointItem *hit = NULL;
RDebugReasonType why = r_debug_wait (dbg, &amp;hit);
if (why == R_DEBUG_REASON_BREAKPOINT &amp;&amp; hit) {
    ut64 pc = r_debug_reg_get (dbg, &quot;PC&quot;);
    // inspect/modify registers or memory
}</pre> <p>Step-and-inspect example (useful for implementing a step debugger):</p> <pre>RDebug *dbg = r_debug_new (0);
// start or attach
r_debug_step (dbg, 1);
if (r_debug_wait (dbg, NULL) == R_DEBUG_REASON_STEP) {
    // make sure registers are synced
    r_debug_reg_sync (dbg, R_REG_TYPE_GPR, false);
    ut64 sp = r_debug_reg_get (dbg, &quot;SP&quot;);
    // read memory via dbg-&gt;iob.read_at or use r_debug_map_get to find protections
}</pre> <p>Executing injected snippets safely:</p> <pre>// prepare the small machine code to run (architecture dependent)
const ut8 code[] = { 0x90, 0x90 }; // nop; nop
ut64 ret = 0;
if (r_debug_execute (dbg, code, sizeof (code), &amp;ret, true, false)) {
    // result available in ret
}</pre> <h2>SEE ALSO</h2>
<p>r_bp(3), r_reg(3), r_anal(3)</p>
