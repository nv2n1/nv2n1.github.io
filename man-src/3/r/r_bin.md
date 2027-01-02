---
title: "r_bin(3)"
name: "r_bin"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_bin/"
description: "r_bin – Radare2 Binary Analysis Library API"
---

<p><code>r_bin</code> – Radare2 Binary Analysis Library API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_bin.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>High-level helpers for opening, inspecting and manipulating executable files are exposed through the <code>r_bin</code> API. It hides loader and format differences behind a uniform set of objects (for example <code>RBin</code> , <code>RBinFile</code> and <code>RBinObject</code> ) and lets callers enumerate symbols, sections, imports, relocations and other useful metadata. The implementation relies on format plugins so callers can work with ELF, PE, Mach-O, DEX and other formats using the same API.</p>
<p>Main responsibilities: probing and opening files, returning parsed metadata, offering demanglers and helpers to read section bytes or line/debug info. The library does not perform control‑flow analysis — use r_anal(3) and r_core(3) for higher level analysis.</p> <h2>INITIALIZATION</h2>
<p>Allocate an <code>RBin</code> context with <var>r_bin_new ()</var> and tear it down with <var>r_bin_free ()</var></p>
<p>To parse a file, initialise an <code>RBinFileOptions</code> with <var>r_bin_file_options_init ()</var> and call <var>r_bin_open ().</var> Keep a reference to the previously selected file if you will open extra files (see examples below); the API provides helpers to switch the &quot;current&quot; file and to delete opened binfiles.</p>
<p><var>RBin *</var> <code>r_bin_new</code>(<var>void</var>)</p>
<p>Create a new binary analysis context. <var>void</var> <code>r_bin_free</code>(<var>RBin *bin</var>)</p>
<p>Free a binary analysis context. <var>bool</var> <code>r_bin_open</code>(<var>RBin *bin</var>, <var>const char *file</var>, <var>RBinFileOptions *opt</var>)</p>
<p>Open a binary file for analysis with given options.</p> <h2>BINARY INFORMATION</h2>
<p>After opening a file the API exposes a compact <code>RBinInfo</code> structure that summarises detected architecture, bits, endianness and a few security-related features (NX, canary, etc.). Use <var>r_bin_get_info ()</var> to obtain it.</p>
<p>Symbol, section and import accessors return either <code>RList</code> or vector types such as <code>RVecRBinSymbol</code> <code>libr/core</code></p>
<p><var>RBinInfo *</var> <code>r_bin_get_info</code>(<var>RBin *bin</var>)</p>
<p>Retrieve general information about the binary (architecture, OS, etc.). <var>RList *</var> <code>r_bin_get_sections</code>(<var>RBin *bin</var>)</p>
<p>Get a list of sections in the binary. <var>RVecRBinSymbol *</var> <code>r_bin_get_symbols_vec</code>(<var>RBin *bin</var>)</p>
<p>Get a vector of symbols for efficient iteration. <var>RList *</var> <code>r_bin_get_entries</code>(<var>RBin *bin</var>)</p>
<p>Get a list of entry points. <var>RList *</var> <code>r_bin_get_strings</code>(<var>RBin *bin</var>)</p>
<p>Get a list of strings in the binary. <var>RRBTree *</var> <code>r_bin_get_relocs</code>(<var>RBin *bin</var>)</p>
<p>Get relocation information. <var>RList *</var> <code>r_bin_get_classes</code>(<var>RBin *bin</var>)</p>
<p>Get a list of classes (for object-oriented binaries).</p> <h2>PLUGIN MANAGEMENT</h2>
<p>Format support is implemented as plugins; the bin API exposes helpers to register or list plugins. Normal callers do not need to manipulate plugin objects directly — opening a file triggers plugin discovery automatically based on the file header and configured extract/load plugins.</p>
<p><var>bool</var> <code>r_bin_plugin_add</code>(<var>RBin *bin</var>, <var>RBinPlugin *plugin</var>)</p>
<p>Add a binary format plugin to the registry. <var>void</var> <code>r_bin_list</code>(<var>RBin *bin</var>, <var>PJ *pj</var>, <var>int format</var>)</p>
<p>List available plugins or loaded binaries (format controls output style).</p> <h2>DEMANGLING</h2>
<p>Radare2 exposes several demanglers. Call <var>r_bin_demangle ()</var> to attempt demangling with an explicit language name or use language-specific helpers like <var>r_bin_demangle_cxx (),</var> <var>r_bin_demangle_rust ()</var> or <var>r_bin_demangle_java ().</var> Pass the current <code>RBinFile</code> when the demangler needs context (for example some Rust and C++ demanglers consult binary metadata or symbol addresses).</p>
<p>Note: these functions return heap-allocated strings that must be freed by the caller.</p>
<p><var>char *</var> <code>r_bin_demangle</code>(<var>RBinFile *binfile</var>, <var>const char *lang</var>, <var>const char *str</var>, <var>ut64 vaddr</var>, <var>bool libs</var>)</p>
<p>Attempt to demangle a string using the specified language and optional vaddr. <var>char *</var> <code>r_bin_demangle_java</code>(<var>const char *str</var>)</p>
<p>Demangle a Java symbol. <var>char *</var> <code>r_bin_demangle_cxx</code>(<var>RBinFile *binfile</var>, <var>const char *str</var>, <var>ut64 vaddr</var>)</p>
<p>Demangle a C++ symbol using optional binary context.</p> <h2>FILE OPERATIONS</h2>
<p>r_bin keeps a notion of a &quot;current&quot; opened <code>RBinFile</code> that many callers use as implicit context (for example demanglers and format-specific helpers). Obtain it with <var>r_bin_cur ().</var></p>
<p>To switch between multiple opened files use <var>r_bin_file_set_cur_binfile ()</var> and use <var>r_bin_file_delete ()</var> to close and remove opened binfiles when no longer required. When opening secondary files from a running program (for example to look up a symbol in libc) save the previous current file, open the new one and restore the old one when finished — see examples below.</p>
<p><var>RBinFile *</var> <code>r_bin_cur</code>(<var>RBin *bin</var>)</p>
<p>Get the current binary file. <var>bool</var> <code>r_bin_select</code>(<var>RBin *bin</var>, <var>const char *arch</var>, <var>int bits</var>, <var>const char *name</var>)</p>
<p>Select a binary object by architecture and name. <var>bool</var> <code>r_bin_file_close</code>(<var>RBin *bin</var>, <var>int bd</var>)</p>
<p>Close a binary file descriptor (helper for raw fd-based operations).</p> <h2>ADDRESS LINE INFORMATION</h2>
<p>If the binary contains debug information the bin API can return address → source mappings through <var>r_bin_addrline_at ().</var></p>
<p>Address line data is stored per <code>RBinFile</code> and callers can reset or iterate the internal storage with <var>r_bin_addrline_reset ()</var> and associated helpers. These facilities are commonly used by frontends to show filename/line information for a given instruction address.</p>
<p><var>RBinAddrline *</var> <code>r_bin_addrline_at</code>(<var>RBin *bin</var>, <var>ut64 addr</var>)</p>
<p>Get debug line information for an address. <var>void</var> <code>r_bin_addrline_reset</code>(<var>RBin *bin</var>)</p>
<p>Reset stored address line information for the current file.</p> <h2>BINARY WRITING</h2>
<p>Lightweight helpers to patch metadata are provided, such as adding a dependency or changing the entry point. These are convenience wrappers and do not replace a full binary rewriter; use them for small modifications exposed in the CLI and plugins.</p>
<p><var>bool</var> <code>r_bin_wr_addlib</code>(<var>RBin *bin</var>, <var>const char *lib</var>)</p>
<p>Add a library dependency to the binary. <var>bool</var> <code>r_bin_wr_entry</code>(<var>RBin *bin</var>, <var>ut64 addr</var>)</p>
<p>Set the entry point address for the current binary.</p> <h2>FILTERING</h2>
<p>Symbol and string filters let callers reduce the amount of reported data (for example hiding platform runtime symbols). Use <var>r_bin_load_filter ()</var> to set filtering rules and <var>r_bin_string_filter ()</var> to test strings against the active filter.</p>
<p><var>void</var> <code>r_bin_load_filter</code>(<var>RBin *bin</var>, <var>ut64 rules</var>)</p>
<p>Load symbol filtering rules into the current context. <var>bool</var> <code>r_bin_string_filter</code>(<var>RBin *bin</var>, <var>const char *str</var>, <var>ut64 addr</var>)</p>
<p>Test whether a given string matches the active string filter.</p> <h2>EXAMPLES</h2>
<p>The examples below show common patterns found in <code>libr/core</code> —opening a secondary file (for example libc), iterating symbols with the vector API and restoring the previous current file; and using the demanglers.</p> <pre>/* Open a file and inspect basic info */
RBin *bin = r_bin_new ();
RBinFileOptions opt;
/* helper that fills sensible defaults */
r_bin_file_options_init (&amp;opt, -1, 0, 0, false);
if (!r_bin_open (bin, &quot;/usr/lib/libc.so.6&quot;, &amp;opt)) {
    fprintf (stderr, &quot;failed to open file0);
    r_bin_free (bin);
    return;
}

/* RBinInfo summarises arch/bits and security features */
RBinInfo *info = r_bin_get_info (bin);
if (info) {
    printf (&quot;file=%s arch=%s bits=%d nx=%d canary=%d0,
        info-&gt;file, info-&gt;arch, info-&gt;bits, info-&gt;has_nx, info-&gt;has_canary);
}

/* Iterate symbols efficiently using the vector API (used in core code) */
RVecRBinSymbol *syms = r_bin_get_symbols_vec (bin);
RBinSymbol *s;
R_VEC_FOREACH (syms, s) {
    const char *name = r_bin_name_tostring (s-&gt;name);
    printf (&quot;%s @ 0x%&quot;PFMT64x&quot;0, name, s-&gt;vaddr);
}

/* When opening helper libraries from a running process, remember to close them */
/* Example pattern (used in dmh_glibc.inc.c):
 *  RBinFile *prev = r_bin_cur (core-&gt;bin);
 *  r_bin_open (core-&gt;bin, path, &amp;opt);
 *  // use core-&gt;bin (current) for lookups
 *  r_bin_file_delete (core-&gt;bin, r_bin_cur (core-&gt;bin)-&gt;id);
 *  r_bin_file_set_cur_binfile (core-&gt;bin, prev);
 */
r_bin_free (bin);</pre> <pre>/* Demangle an identifier using the current file context */
RBin *bin = r_bin_new ();
/* open file earlier and make it the current file */
RBinFile *cur = r_bin_cur (bin);
char *dem = r_bin_demangle_cxx (cur, &quot;_ZN4Test4funcEi&quot;, 0);
if (dem) {
    puts (dem);
    free (dem);
}
r_bin_free (bin);</pre> <h2>SEE ALSO</h2>
<p>r_core(3), r_anal(3), r_flag(3)</p> <h2>AUTHORS</h2>
<p>The radare2 project team.</p>
