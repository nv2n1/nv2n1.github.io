---
title: "r_bp(3)"
name: "r_bp"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_bp/"
description: "This section provides the manual page name and a short description of the `r_bp` library so you can quickly identify the purpose of the document. r_bp – radare2 breakpoint library"
---

<p>This section provides the manual page name and a short description of the `r_bp` library so you can quickly identify the purpose of the document. <code>r_bp</code> – radare2 breakpoint library</p> <h2>SYNOPSIS</h2>
<pre><code>The synopsis shows the primary header to include when using the `r_bp` API and gives a high-level cue about how to reference the functions described in this manual.
#include &lt;r_bp.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This section gives an overview of the `r_bp` library and the kinds of breakpoint and watchpoint functionality it provides.</p>
<p>The <code>r_bp</code> library provides breakpoint management for radare2, supporting software breakpoints, hardware breakpoints, watchpoints, and conditional breakpoints across different architectures.</p>
<p>The core structure is <var>RBreakpoint</var>, which manages breakpoint lists, plugins, and tracing functionality.</p> <h2>INITIALIZATION</h2>
<p>The initialization section describes how to create and destroy a breakpoint context — the starting point for using the `r_bp` API. <var>RBreakpoint *</var> <code>r_bp_new</code>(<var>void</var>)</p>
<p>Creates a new breakpoint context with built-in plugins loaded.</p>
<p><var>RBreakpoint *</var> <code>r_bp_free</code>(<var>RBreakpoint *bp</var>)</p>
<p>Frees all resources associated with the breakpoint context.</p> <h2>BREAKPOINT MANAGEMENT</h2>
<p>This section documents functions to add, remove and manage individual breakpoints and watchpoints — the core primitives for inserting and removing breakpoints. <var>RBreakpointItem *</var> <code>r_bp_add_sw</code>(<var>RBreakpoint *bp</var>, <var>ut64 addr</var>, <var>int size</var>, <var>int perm</var>)</p>
<p>Adds a software breakpoint at the specified address.</p>
<p><var>RBreakpointItem *</var> <code>r_bp_add_hw</code>(<var>RBreakpoint *bp</var>, <var>ut64 addr</var>, <var>int size</var>, <var>int perm</var>)</p>
<p>Adds a hardware breakpoint at the specified address.</p>
<p><var>RBreakpointItem *</var> <code>r_bp_watch_add</code>(<var>RBreakpoint *bp</var>, <var>ut64 addr</var>, <var>int size</var>, <var>int hw</var>, <var>int rw</var>)</p>
<p>Adds a watchpoint at the specified address.</p>
<p><var>bool</var> <code>r_bp_del</code>(<var>RBreakpoint *bp</var>, <var>ut64 addr</var>)</p>
<p>Deletes the breakpoint at the specified address.</p>
<p><var>bool</var> <code>r_bp_del_all</code>(<var>RBreakpoint *bp</var>)</p>
<p>Deletes all breakpoints.</p> <h2>BREAKPOINT CONTROL</h2>
<p>Breakpoint control functions let you enable, disable or change the state of breakpoints globally or individually; this section explains those controls. <var>RBreakpointItem *</var> <code>r_bp_enable</code>(<var>RBreakpoint *bp</var>, <var>ut64 addr</var>, <var>int set</var>, <var>int count</var>)</p>
<p>Enables or disables the breakpoint at the specified address.</p>
<p><var>void</var> <code>r_bp_enable_all</code>(<var>RBreakpoint *bp</var>, <var>int set</var>)</p>
<p>Enables or disables all breakpoints.</p> <h2>BREAKPOINT QUERY</h2>
<p>Query helpers let you inspect and locate breakpoints by address or permissions; use these when you need to check whether a breakpoint is present or which breakpoint covers an address. <var>RBreakpointItem *</var> <code>r_bp_get_at</code>(<var>RBreakpoint *bp</var>, <var>ut64 addr</var>)</p>
<p>Gets the breakpoint at the specified address.</p>
<p><var>RBreakpointItem *</var> <code>r_bp_get_in</code>(<var>RBreakpoint *bp</var>, <var>ut64 addr</var>, <var>int perm</var>)</p>
<p>Gets the breakpoint that covers the specified address with the given permissions.</p>
<p><var>int</var> <code>r_bp_in</code>(<var>RBreakpoint *bp</var>, <var>ut64 addr</var>, <var>int perm</var>)</p>
<p>Checks if there's a breakpoint at the specified address with the given permissions.</p> <h2>BREAKPOINT LISTING</h2>
<p>Listing utilities produce human-readable or machine-oriented representations of the current breakpoints and provide counts and summaries for diagnostics. <var>char *</var> <code>r_bp_list</code>(<var>RBreakpoint *bp</var>, <var>int rad</var>)</p>
<p>Lists all breakpoints in the specified format.</p>
<p><var>int</var> <code>r_bp_size</code>(<var>RBreakpoint *bp</var>)</p>
<p>Returns the number of breakpoints.</p> <h2>CONDITIONAL BREAKPOINTS</h2>
<p>Conditional breakpoints allow expressions or conditions to be attached to breakpoints so they only trigger when the condition holds; this section covers adding and removing those conditions. <var>bool</var> <code>r_bp_add_cond</code>(<var>RBreakpoint *bp</var>, <var>const char *cond</var>)</p>
<p>Adds a conditional breakpoint with the specified condition.</p>
<p><var>bool</var> <code>r_bp_del_cond</code>(<var>RBreakpoint *bp</var>, <var>int idx</var>)</p>
<p>Deletes the conditional breakpoint at the specified index.</p> <h2>FAULT BREAKPOINTS</h2>
<p>Fault breakpoints are used to detect memory faults or exceptional accesses; this short section explains how to register fault-related breakpoints. <var>void</var> <code>r_bp_add_fault</code>(<var>RBreakpoint *bp</var>, <var>ut64 addr</var>, <var>int size</var>, <var>int perm</var>)</p>
<p>Adds a fault breakpoint at the specified address.</p> <h2>TRACING</h2>
<p>Tracing features let you record execution or breakpoint hit information; the functions here enable per-breakpoint or global tracing behavior. <var>bool</var> <code>r_bp_set_trace</code>(<var>RBreakpoint *bp</var>, <var>ut64 addr</var>, <var>int set</var>)</p>
<p>Enables or disables tracing for the breakpoint at the specified address.</p>
<p><var>void</var> <code>r_bp_set_trace_all</code>(<var>RBreakpoint *bp</var>, <var>int set</var>)</p>
<p>Enables or disables tracing for all breakpoints.</p> <h2>PLUGINS</h2>
<p>The plugin API lets you extend the breakpoint system with custom backends or behavior; use these functions to register and select plugins. <var>int</var> <code>r_bp_plugin_add</code>(<var>RBreakpoint *bp</var>, <var>RBreakpointPlugin *plugin</var>)</p>
<p>Adds a breakpoint plugin.</p>
<p><var>int</var> <code>r_bp_plugin_remove</code>(<var>RBreakpoint *bp</var>, <var>RBreakpointPlugin *plugin</var>)</p>
<p>Removes a breakpoint plugin.</p>
<p><var>int</var> <code>r_bp_use</code>(<var>RBreakpoint *bp</var>, <var>const char *name</var>, <var>int bits</var>)</p>
<p>Selects the breakpoint plugin to use.</p> <h2>RESTORATION</h2>
<p>Restoration functions provide a way to reapply or rollback breakpoint changes, for example when resuming or detaching from a process. <var>int</var> <code>r_bp_restore</code>(<var>RBreakpoint *bp</var>, <var>bool set</var>)</p>
<p>Restores all breakpoints to their original state.</p>
<p><var>void</var> <code>r_bp_restore_one</code>(<var>RBreakpoint *bp</var>, <var>RBreakpointItem *b</var>, <var>bool set</var>)</p>
<p>Restores a single breakpoint.</p> <h2>TRAPTRACE</h2>
<p>Trap tracing collects ranges and events for traps and exceptions; this section shows how to enable, reset and manage those ranges. <var>void</var> <code>r_bp_traptrace_enable</code>(<var>RBreakpoint *bp</var>, <var>int enable</var>)</p>
<p>Enables or disables trap tracing.</p>
<p><var>void</var> <code>r_bp_traptrace_reset</code>(<var>RBreakpoint *bp</var>, <var>int hard</var>)</p>
<p>Resets trap tracing.</p>
<p><var>int</var> <code>r_bp_traptrace_add</code>(<var>RBreakpoint *bp</var>, <var>ut64 from</var>, <var>ut64 to</var>)</p>
<p>Adds a trap trace range.</p> <h2>BREAKPOINT TYPES</h2>
<p>This section enumerates the supported breakpoint kinds and briefly explains their intended use-cases and differences. The library supports different breakpoint types:</p>
<dl> 
<dt><code>R_BP_TYPE_SW</code></dt> 
<dd>Software breakpoint</dd> 
<dt><code>R_BP_TYPE_HW</code></dt> 
<dd>Hardware breakpoint</dd> 
<dt><code>R_BP_TYPE_COND</code></dt> 
<dd>Conditional breakpoint</dd> 
<dt><code>R_BP_TYPE_FAULT</code></dt> 
<dd>Fault breakpoint</dd>
</dl> <h2>PERMISSIONS</h2>
<p>Permission flags describe what kind of memory accesses the breakpoint should monitor; consult these when creating watchpoints or specifying protection semantics. Breakpoints can have different permissions:</p>
<dl> 
<dt><code>R_BP_PROT_EXEC</code></dt> 
<dd>Execute permission</dd> 
<dt><code>R_BP_PROT_WRITE</code></dt> 
<dd>Write permission</dd> 
<dt><code>R_BP_PROT_READ</code></dt> 
<dd>Read permission</dd> 
<dt><code>R_BP_PROT_ACCESS</code></dt> 
<dd>Access permission</dd>
</dl> <h2>EXAMPLES</h2>
<p>The examples section provides short code snippets demonstrating common tasks like creating contexts, adding breakpoints, hardware breakpoints, watchpoints, and conditional breakpoints — use these as a quick reference for typical usage. Basic breakpoint setup:</p> <pre>RBreakpoint *bp = r_bp_new();
RBreakpointItem *b = r_bp_add_sw(bp, 0x400000, 1, R_BP_PROT_EXEC);</pre> <p>Hardware breakpoint:</p> <pre>RBreakpointItem *hw = r_bp_add_hw(bp, 0x400010, 4, R_BP_PROT_EXEC);</pre> <p>Watchpoint:</p> <pre>RBreakpointItem *wp = r_bp_watch_add(bp, 0x600000, 8, 1, R_BP_PROT_WRITE);</pre> <p>Conditional breakpoint:</p> <pre>r_bp_add_cond(bp, &quot;rax == 0x1234&quot;);</pre> <h2>SEE ALSO</h2>
<p>r_debug(3), r_io(3)</p>
