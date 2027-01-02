---
title: "r_reg(3)"
name: "r_reg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_reg/"
description: "r_reg – radare2 register management library"
---

<p><code>r_reg</code> – radare2 register management library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_reg.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_reg</code> API implements a portable register model used across analysis, emulation and debugging subsystems in radare2. It exposes typed register items, aliases (roles like PC/SP), an arena to push/pop register snapshots and helpers to read/write register values in different representations.</p> <h2>INITIALIZATION</h2>
<p>A register context must be created before use; the context owns profiles, the arena and the register list. Typical callers are the analysis engine and the debugger which keep separate register contexts. <var>RReg *</var> <code>r_reg_new</code>(<var>void</var>)</p>
<p>Creates a new register context.</p>
<p><var>void</var> <code>r_reg_free</code>(<var>RReg *reg</var>)</p>
<p>Frees all resources associated with the register context.</p> <h2>PROFILES</h2>
<p>Profiles describe which registers exist, their sizes and roles. Profiles are loaded from strings or files and are used by analysis and ESIL to map register names and roles. <var>bool</var> <code>r_reg_set_profile</code>(<var>RReg *reg</var>, <var>const char *profile</var>)</p>
<p>Loads a profile from a file path.</p>
<p><var>bool</var> <code>r_reg_set_profile_string</code>(<var>RReg *reg</var>, <var>const char *profile</var>)</p>
<p>Loads a profile directly from a string buffer.</p>
<p><var>char *</var> <code>r_reg_profile_to_cc</code>(<var>RReg *reg</var>)</p>
<p>Dumps the profile as C-compatible declarations (used by tools).</p> <h2>REGISTER ACCESS</h2>
<p>Register names and roles are the primary API for callers that only need scalar accesses. Use the typed APIs when you need float/double/packed values. <var>RRegItem *</var> <code>r_reg_get</code>(<var>RReg *reg</var>, <var>const char *name</var>, <var>int type</var>)</p>
<p>Retrieve a register item by name; pass type as -1 to ignore type.</p>
<p><var>ut64</var> <code>r_reg_getv</code>(<var>RReg *reg</var>, <var>const char *name</var>)</p>
<p>Get a 64-bit value for register `name`. This is the most common convenience function used throughout the codebase (analysis, esil, debug).</p>
<p><var>bool</var> <code>r_reg_setv</code>(<var>RReg *reg</var>, <var>const char *name</var>, <var>ut64 val</var>)</p>
<p>Set a 64-bit value for register `name`. ESIL and many subsystems call this to perform register writes.</p>
<p><var>ut64</var> <code>r_reg_get_value_by_role</code>(<var>RReg *reg</var>, <var>RRegAlias alias</var>)</p>
<p>Get the value of a register given its alias role (for example `R_REG_ALIAS_PC`). Useful when code works with roles instead of concrete names.</p> <h2>REGISTER VALUES</h2>
<p>When working with non-integer registers (floating point, long double) or when manipulating sub-parts of registers, use the typed getters/setters. <var>ut64</var> <code>r_reg_get_value</code>(<var>RReg *reg</var>, <var>RRegItem *item</var>)</p>
<p>Return the integer value of a register item.</p>
<p><var>bool</var> <code>r_reg_set_value</code>(<var>RReg *reg</var>, <var>RRegItem *item</var>, <var>ut64 value</var>)</p>
<p>Set the integer value for a register item.</p>
<p><var>float</var> <code>r_reg_get_float</code>(<var>RReg *reg</var>, <var>RRegItem *item</var>)</p>
<p>Get a `float` value from the register item when applicable.</p>
<p><var>double</var> <code>r_reg_get_double</code>(<var>RReg *reg</var>, <var>RRegItem *item</var>)</p>
<p>Get a `double` value from the register item when applicable.</p>
<p><var>long double</var> <code>r_reg_get_longdouble</code>(<var>RReg *reg</var>, <var>RRegItem *item</var>)</p>
<p>Get a long double value (useful for extended FP registers).</p>
<p><var>bool</var> <code>r_reg_set_longdouble</code>(<var>RReg *reg</var>, <var>RRegItem *item</var>, <var>long double value</var>)</p>
<p>Set a long double value in the register item.</p> <h2>REGISTER LISTS</h2>
<p>You can iterate registers by type (GPR, FPU, vector, flags). This is commonly used to serialize register state or when emitting a register snapshot. <var>RList *</var> <code>r_reg_get_list</code>(<var>RReg *reg</var>, <var>int type</var>)</p>
<p>Return a list of `RRegItem` for the requested type.</p>
<p><var>RRegItem *</var> <code>r_reg_index_get</code>(<var>RReg *reg</var>, <var>int idx</var>)</p>
<p>Get a register item by absolute index.</p> <h2>ALIASES</h2>
<p>Aliases map roles to concrete register names for each profile (for example `PC` -&gt; `rip` on x86_64). Use them when code should be architecture agnostic. <var>bool</var> <code>r_reg_alias_setname</code>(<var>RReg *reg</var>, <var>RRegAlias alias</var>, <var>const char *name</var>)</p>
<p>Assign a name to an alias role.</p>
<p><var>const char *</var> <code>r_reg_alias_getname</code>(<var>RReg *reg</var>, <var>RRegAlias alias</var>)</p>
<p>Return the concrete register name for the alias.</p>
<p><var>const char *</var> <code>r_reg_alias_tostring</code>(<var>RRegAlias alias</var>)</p>
<p>Return a textual representation of the alias role.</p> <h2>ARENA MANAGEMENT</h2>
<p>The arena allows temporarily changing registers and restoring them later. This is heavily used by analysis passes and by debugger backends when peeking or modifying registers without permanently changing the user-visible state. <var>int</var> <code>r_reg_arena_push</code>(<var>RReg *reg</var>)</p>
<p>Push the current register snapshot to the arena stack and return the new stack depth.</p>
<p><var>void</var> <code>r_reg_arena_pop</code>(<var>RReg *reg</var>)</p>
<p>Pop the last snapshot and restore register values to that state.</p>
<p><var>ut8 *</var> <code>r_reg_get_bytes</code>(<var>RReg *reg</var>, <var>int type</var>, <var>int *size</var>)</p>
<p>Get a packed byte representation of registers of `type` (useful to copy to a target or to compute diffs).</p>
<p><var>bool</var> <code>r_reg_set_bytes</code>(<var>RReg *reg</var>, <var>int type</var>, <var>const ut8 *buf</var>, <var>const int len</var>)</p>
<p>Set the bytes for registers of `type` from a buffer.</p> <h2>CONDITIONS</h2>
<p>Helpers convert CPU flags into boolean conditions (equal, greater etc.) and back. These are used by ESIL and analysis to evaluate branching conditions. <var>bool</var> <code>r_reg_cond</code>(<var>RReg *r</var>, <var>int type</var>)</p>
<p>Evaluate a condition represented by `type` using the current register flags. For example `R_REG_COND_EQ` checks the zero flag.</p>
<p><var>RRegFlags *</var> <code>r_reg_cond_retrieve</code>(<var>RReg *r</var>, <var>RRegFlags *f</var>)</p>
<p>Fill the `RRegFlags` structure from the current register flags (fields like zero, carry, sign) so callers can inspect or modify them.</p>
<p><var>void</var> <code>r_reg_cond_apply</code>(<var>RReg *r</var>, <var>RRegFlags *f</var>)</p>
<p>Apply a `RRegFlags` structure back into the register context.</p> <h2>USAGE NOTES</h2>
<p>The typical usage patterns found in the codebase are:</p>
<dl> 
 
<dd>When analyzing or emulating instructions, push the arena, modify registers (for example set `PC` to the next address), run the evaluation (ESIL or analysis) and pop the arena to restore the original state. Files that follow this pattern include `libr/core/canal.c` and `libr/core/cmd_debug.inc.c`.</dd> 
 
<dd>Use `r_reg_getv`/`r_reg_setv` for most reads/writes because they are simple and fast wrappers over the typed APIs. ESIL registers also call `r_reg_setv` through `.reg_write` hooks.</dd> 
 
<dd>When code needs to be architecture-agnostic prefer `r_reg_get_value_by_role` or `r_reg_alias_getname` instead of hard-coded register names.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This example shows a common pattern used across radare2: read PC/SP, temporarily modify registers to simulate an instruction and restore the previous state.</p> <pre>// obtain the register context from core
RReg *reg = core-&gt;anal-&gt;reg;
// read program counter and stack pointer
ut64 pc = r_reg_getv (reg, &quot;PC&quot;);
ut64 sp = r_reg_getv (reg, &quot;SP&quot;);
// create a temporary snapshot
r_reg_arena_push (reg);
// modify registers for analysis/emulation
r_reg_setv (reg, &quot;PC&quot;, pc + insn_size);
// run evaluation or analysis using modified registers...
// restore previous register state
r_reg_arena_pop (reg);</pre> <p>Another practical example: retrieving an alias value (role based)</p> <pre>// get program counter regardless of arch-specific name
ut64 pc = r_reg_get_value_by_role (reg, R_REG_ALIAS_PC);</pre> <p>ESIL integration note:</p> <pre>// ESIL uses r_reg_setv as the register write callback:
// in libr/esil/esil.c: .reg_write = (REsilRegWrite)r_reg_setv
// so using r_reg_setv keeps behavior consistent with ESIL expectations.</pre> <h2>SEE ALSO</h2>
<p>r_anal(3), r_esil(3)</p>
