---
title: "r_syscall(3)"
name: "r_syscall"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_syscall/"
description: "r_syscall – radare2 syscall information library"
---

<p><code>r_syscall</code> – radare2 syscall information library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_syscall.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_syscall</code> API provides a lightweight, architecture- and OS-aware syscall database used by radare2 components such as the assembler, disassembler and analyzer. It exposes utilities to load platform specific syscall tables, query syscall names and numbers, parse syscall item descriptions and access related system registers and I/O port mappings.</p>
<p>The primary object is <var>RSyscall</var>, which holds loaded SDB databases and small lookup helpers. The API is designed for fast in-process lookups and shallow ownership rules: callers allocate and free the context with the provided constructors and share references with <code>r_syscall_ref</code>(<var>RSyscall *sc</var>).</p> <h2>INITIALIZATION</h2>
<p>Create and destroy syscall contexts using the following helpers. The constructor returns a new, zero-initialized context with internal SDB containers ready to be loaded by <code>r_syscall_setup</code>(<var>RSyscall *s</var>, <var>const char *arch</var>, <var>int bits</var>, <var>const char *cpu</var>, <var>const char *os</var>).</p>
<p><var>RSyscall *</var> <code>r_syscall_new</code>(<var>void</var>)</p>
<p>Allocates and returns a new <var>RSyscall</var> instance. New instances have internal SDB fields allocated and default platform values set (but no syscall data loaded until <code>r_syscall_setup</code>(<var>RSyscall *s</var>, <var>const char *arch</var>, <var>int bits</var>, <var>const char *cpu</var>, <var>const char *os</var>, <var>is</var>, <var>called).</var>)</p>
<p><var>void</var> <code>r_syscall_free</code>(<var>RSyscall *ctx</var>)</p>
<p>Decrements the reference counter and frees the context when no more references remain. The API uses simple reference counting; use <code>r_syscall_ref</code>(<var>RSyscall *sc</var>, <var>to</var>, <var>create</var>, <var>an</var>, <var>additional</var>, <var>reference</var>, <var>when</var>, <var>sharing</var>, <var>the</var>, <var>object</var>, <var>between</var>, <var>subsystems</var>, <var>(for</var>, <var>example</var>, <var>binding</var>, <var>the</var>, <var>analyzer</var>, <var>and</var>, <var>assembler</var>, <var>to</var>, <var>the</var>, <var>same</var>, <var>syscall</var>, <var>database).</var>)</p> <h2>SETUP</h2>
<p>Loading the correct syscall and sysregs tables for the target platform is done with <var>bool</var> <code>r_syscall_setup</code>(<var>RSyscall *s</var>, <var>const char *arch</var>, <var>int bits</var>, <var>const char *cpu</var>, <var>const char *os</var>)</p>
<p>Call this after creating the context (or when the target architecture / OS changes). The function chooses the appropriate SDB file (or embedded gperf table) using the pattern &quot;syscall/&lt;os&gt;-&lt;arch&gt;-&lt;bits&gt;&quot; and &quot;sysregs/&lt;arch&gt;-&lt;bits&gt;-&lt;cpu&gt;&quot;.</p>
<p>Typical usage: the assembler/disassembler initializes its local syscall context and calls <code>r_syscall_setup</code>(<var>RSyscall *s</var>, <var>const char *arch</var>, <var>int bits</var>, <var>const char *cpu</var>, <var>const char *os</var>, <var>with</var>, <var>the</var>, <var>same</var>, <var>parameters</var>, <var>used</var>, <var>to</var>, <var>configure</var>, <var>the</var>, <var>engine.</var>, <var>Example</var>, <var>from</var>, <var>`libr/main/rasm2.c`:</var>)</p> <pre>as-&gt;a-&gt;syscall = r_syscall_new();
r_syscall_setup (as-&gt;a-&gt;syscall, arch, bits, as-&gt;opt.cpu, as-&gt;opt.kernel);</pre> <p>Note: the function normalizes common aliases (for example `android` -&gt; `linux`) and may switch internal defaults for certain architectures (e.g. x86 syscall port tables).</p> <h2>LOOKUP BY NUMBER AND NAME</h2>
<p>The main operations allow mapping from numbers to names (and more structured items), and from names to numbers. These helpers are the most used by analysis and assembly codepaths.</p>
<p><var>RSyscallItem *</var> <code>r_syscall_get</code>(<var>RSyscall *ctx</var>, <var>int num</var>, <var>int swi</var>)</p>
<p>Given a syscall number and an optional software interrupt selector (swi), returns a newly allocated <var>RSyscallItem</var> describing the syscall (name, number, swi and argument information). The caller owns the returned item and must free it with <code>r_syscall_item_free</code>(<var>RSyscallItem *si</var>).</p>
<p>Example (used in `libr/core/canal.c` to label discovered SWI instructions):</p> <pre>int sig = r_syscall_get_num (core-&gt;anal-&gt;syscall, sysnumstr);
RSyscallItem *si = r_syscall_get (core-&gt;anal-&gt;syscall, snv, -1);
if (si) {
    // annotate flags or print name
    r_flag_set_next (core-&gt;flags, r_strf (&quot;syscall.%s&quot;, si-&gt;name), cur, 1);
    r_syscall_item_free (si);
} else {
    r_flag_set_next (core-&gt;flags, r_strf (&quot;syscall.%d&quot;, snv), cur, 1);
}</pre> <p><var>int</var> <code>r_syscall_get_num</code>(<var>RSyscall *ctx</var>, <var>const char *str</var>)</p>
<p>Look up the numerical identifier for a syscall by name. This returns -1 on errors or when the database is not loaded. Commonly used when an assembler or scripting helper needs to convert textual syscall names into numbers to emit proper immediates.</p>
<p>Example: get the syscall number for `write`:</p> <pre>int write_num = r_syscall_get_num (sc, &quot;write&quot;);</pre> <p><var>const char *</var> <code>r_syscall_get_i</code>(<var>RSyscall *ctx</var>, <var>int num</var>, <var>int swi</var>)</p>
<p>Returns the raw string key for a syscall entry (often the dotted key stored in the SDB). This helper is useful when you only need the textual mapping without allocating a full <var>RSyscallItem</var>.</p> <h2>LISTING</h2>
<p><var>RList *</var> <code>r_syscall_list</code>(<var>RSyscall *ctx</var>)</p>
<p>Enumerate the syscalls currently available for the loaded configuration. The function returns a newly allocated <var>RList</var> of <var>RSyscallItem</var> objects; the caller is responsible for the list and item deallocation. Use this when building UIs or dump utilities that need a complete picture of the available syscall set.</p> <pre>RList *list = r_syscall_list (sc);
// iterate and free using r_list_foreach or r_list_pop</pre> <h2>SYSREGS AND I/O PORTS</h2>
<p>Some platforms provide named system registers (sysregs) and well-known I/O port names. These helpers query the loaded sysregs DB or fall back to small built-in tables.</p>
<p><var>const char *</var> <code>r_syscall_sysreg</code>(<var>RSyscall *s</var>, <var>const char *type</var>, <var>ut64 num</var>)</p>
<p>Return a string describing a system register or resource of a given <var>type</var> (for example `io`, `sr` or vendor-specific namespaces) indexed by <var>num</var>. <var>The string points into the SDB internal storage and must not be freed by the caller.</var></p>
<p><var>const char *</var> <code>r_syscall_get_io</code>(<var>RSyscall *s</var>, <var>int ioport</var>)</p>
<p>Convenience wrapper to get an I/O port name by number. Internally it tries `r_syscall_sysreg (s, &quot;io&quot;, ioport)` first and then consults a small in-memory table for common ports (for example on x86).</p> <h2>SYSITEM CREATION AND LIFETIME</h2>
<p><var>RSyscallItem *</var> <code>r_syscall_item_new_from_string</code>(<var>const char *name</var>, <var>const char *s</var>)</p>
<p>Parse a compact SDB-style syscall description string and return an allocated <var>RSyscallItem</var>. <var>The format is typically a comma separated string describing the swi, number, argument count and argument descriptors. This helper is used internally by the lookup functions and is exposed for tools that need to construct items from raw SDB values.</var></p>
<p><var>void</var> <code>r_syscall_item_free</code>(<var>RSyscallItem *si</var>)</p>
<p>Free an item previously returned by the API.</p> <h2>SOFTWARE INTERRUPTS (SWI)</h2>
<p>Some architectures multiplex syscall tables through different SWI numbers or selectors. The API exposes a small helper to retrieve the current default SWI for the loaded database.</p>
<p><var>int</var> <code>r_syscall_get_swi</code>(<var>RSyscall *s</var>)</p>
<p>Returns the default software interrupt number used by the currently loaded syscall table, or -1 on error.</p>
<p>Typical callers pass `-1` for the `swi` parameter of <code>r_syscall_get</code>(<var>RSyscall *ctx</var>, <var>int num</var>, <var>int swi</var>), which causes the implementation to substitute the configured default value (see the internal `getswi` helper used by the library).</p> <h2>EXAMPLES</h2>
<p>This section contains practical code snippets extracted from radare2 sources showing common usage patterns.</p>
<p>1) Binding and sharing a syscall context between analyzer and assembler:</p> <pre>// when initializing core subsystems
core-&gt;rasm-&gt;syscall = r_syscall_ref (core-&gt;anal-&gt;syscall); // share reference

// when creating an independent assembler context (rasm2 example)
as-&gt;a-&gt;syscall = r_syscall_new();
r_syscall_setup (as-&gt;a-&gt;syscall, arch, bits, as-&gt;opt.cpu, as-&gt;opt.kernel);</pre> <p>2) Annotating discovered SWI instructions in the analysis pipeline (from `libr/core/canal.c`):</p> <pre>int snv = (arch == R2_ARCH_THUMB)? op.val: (int)r_reg_getv (core-&gt;anal-&gt;reg, sn);
if (snv &gt; 0 &amp;&amp; snv &lt; 0xFFFF) {
    RSyscallItem *si = r_syscall_get (core-&gt;anal-&gt;syscall, snv, -1);
    if (si) {
        r_flag_set_next (core-&gt;flags, r_strf (&quot;syscall.%s&quot;, si-&gt;name), cur, 1);
        r_syscall_item_free (si);
    } else {
        r_flag_set_next (core-&gt;flags, r_strf (&quot;syscall.%d&quot;, snv), cur, 1);
    }
}</pre> <p>3) Looking up a numeric value from a textual name for assembly and scripting helpers:</p> <pre>int num = r_syscall_get_num (sc, &quot;write&quot;);
if (num &gt;= 0) {
    // emit syscall immediate or use it in analysis
}</pre> <p>4) Enumerating and printing all loaded syscalls:</p> <pre>RList *list = r_syscall_list (sc);
RListIter *it;
RSyscallItem *si;
r_list_foreach (list, it, si) {
    printf (&quot;%s: swi=%d num=%d args=%d0, si-&gt;name, si-&gt;swi, si-&gt;num, si-&gt;args);
}
r_list_free (list);</pre> <h2>SEE ALSO</h2>
<p>r_anal(3), r_esil(3)</p>
