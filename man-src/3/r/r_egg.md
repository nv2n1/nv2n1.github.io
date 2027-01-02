---
title: "r_egg(3)"
name: "r_egg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_egg/"
description: "r_egg – radare2 egg shellcode generation library"
---

<p><code>r_egg</code> – radare2 egg shellcode generation library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_egg.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_egg</code> library provides shellcode generation capabilities for radare2, allowing users to write shellcode in a high-level language and compile it to machine code. It supports multiple architectures and provides a framework for creating, compiling, and executing shellcode.</p>
<p>The core structure is <var>REgg</var>, which manages source code, compiled binary, assembler, syscall information, and language parsing.</p> <h2>INITIALIZATION</h2>
<p>This section describes functions to create, initialize and free an REgg context and contains helpers to (re)configure the embedded language parser and state used during compilation. <var>REgg *</var> <code>r_egg_new</code>(<var>void</var>)</p>
<p>Creates a new egg context with default settings.</p>
<p><var>void</var> <code>r_egg_free</code>(<var>REgg *egg</var>)</p>
<p>Frees all resources associated with the egg context. Pp <var>void</var> <code>r_egg_reset</code>(<var>REgg *egg</var>)</p>
<p>Resets the egg context state so it can be reused for a new compilation.</p>
<p><var>char *</var> <code>r_egg_tostring</code>(<var>REgg *egg</var>)</p>
<p>Returns a textual representation of the egg internal state (for debugging).</p>
<p><var>void</var> <code>r_egg_lang_init</code>(<var>REgg *egg</var>)</p>
<p>Initializes the embedded language parser state (`egg-&gt;lang`).</p>
<p><var>void</var> <code>r_egg_lang_free</code>(<var>REgg *egg</var>)</p>
<p>Frees resources allocated by the embedded language parser.</p>
<p><var>bool</var> <code>r_egg_setup</code>(<var>REgg *egg</var>, <var>const char *arch</var>, <var>int bits</var>, <var>int endian</var>, <var>const char *os</var>)</p>
<p>Configures the egg context for the specified architecture, bitness, endianness, and operating system.</p> <h2>LOADING CODE</h2>
<p>Functions to load egg source from strings or files, append fragments, and manage include paths and ancillary source used during compilation. <var>void</var> <code>r_egg_load</code>(<var>REgg *egg</var>, <var>const char *code</var>, <var>int format</var>)</p>
<p>Loads source code into the egg context. `format` indicates input style (egg/c).</p>
<p><var>void</var> <code>r_egg_append</code>(<var>REgg *egg</var>, <var>const char *src</var>)</p>
<p>Appends additional source code to the egg context.</p> <h2>COMPILATION</h2>
<p>Compilation is generally a two-step process: parse/compile the egg language into an intermediate representation, then assemble that IR into machine code. This section lists helpers for both stages and utilities to obtain assembly listings for inspection. <var>bool</var> <code>r_egg_compile</code>(<var>REgg *egg</var>)</p>
<p>Compiles the loaded source code into intermediate representation.</p>
<p><var>bool</var> <code>r_egg_assemble</code>(<var>REgg *egg</var>)</p>
<p>Assembles the compiled code into machine code.</p>
<p><var>bool</var> <code>r_egg_assemble_asm</code>(<var>REgg *egg</var>, <var>char **asm_list</var>)</p>
<p>Assembles the code and returns the assembly listing in `asm_list`.</p> <h2>EXECUTION</h2>
<p>Functions that run the generated shellcode either directly or via a ROP execution helper; frontends use these to invoke or emulate the generated payload. <var>int</var> <code>r_egg_run</code>(<var>REgg *egg</var>)</p>
<p>Executes the compiled shellcode.</p>
<p><var>int</var> <code>r_egg_run_rop</code>(<var>REgg *egg</var>)</p>
<p>Executes the shellcode using ROP (Return-Oriented Programming) techniques.</p> <h2>OUTPUT</h2>
<p>Functions to access compilation results: the raw binary buffer, the original source text, and the emitted assembly listing. These are commonly used by frontends to print, save or further process the produced artifacts. <var>RBuffer *</var> <code>r_egg_get_bin</code>(<var>REgg *egg</var>)</p>
<p>Returns the compiled binary code as a buffer.</p>
<p><var>char *</var> <code>r_egg_get_source</code>(<var>REgg *egg</var>)</p>
<p>Returns the source code.</p>
<p><var>char *</var> <code>r_egg_get_assembly</code>(<var>REgg *egg</var>)</p>
<p>Returns the assembly representation of the compiled code.</p> <h2>SYSCALLS</h2>
<p>Helpers to insert syscall invocations and to manage syscall-related language state (argument marshaling, syscall table entries and emitted code). <var>void</var> <code>r_egg_syscall</code>(<var>REgg *egg</var>, <var>const char *arg</var>, <var>...</var>)</p>
<p>Adds a syscall instruction to the shellcode.</p> <h2>MEMORY MANAGEMENT</h2>
<p>Functions to reserve and manipulate data used by generated code: allocate space, place strings and manage small data patches emitted into the output buffer. <var>void</var> <code>r_egg_alloc</code>(<var>REgg *egg</var>, <var>int n</var>)</p>
<p>Allocates memory in the shellcode.</p> <h2>CONTROL FLOW</h2>
<p>Labeling, branching and conditional helpers used by the egg language to implement control flow constructs such as labels, if/while blocks and simple arithmetic operations. <var>void</var> <code>r_egg_label</code>(<var>REgg *egg</var>, <var>const char *name</var>)</p>
<p>Defines a label in the shellcode.</p>
<p><var>void</var> <code>r_egg_if</code>(<var>REgg *egg</var>, <var>const char *reg</var>, <var>char cmp</var>, <var>int v</var>)</p>
<p>Adds a conditional statement.</p> <h2>RAW CODE</h2>
<p>Low-level helpers to insert raw bytes or preassembled snippets directly into the output buffer for cases where the high-level language cannot express a pattern or when hand-crafted machine code is required. <var>bool</var> <code>r_egg_raw</code>(<var>REgg *egg</var>, <var>const ut8 *b</var>, <var>int len</var>)</p>
<p>Inserts raw binary code into the shellcode.</p> <h2>ENCODING</h2>
<p>Encoder and shellcode-template helpers. Encoders transform the produced binary (for obfuscation or packing) while shellcode templates provide parameterizable payloads and generators that frontends may select. <var>bool</var> <code>r_egg_encode</code>(<var>REgg *egg</var>, <var>const char *name</var>)</p>
<p>Applies an encoder to the shellcode.</p>
<p><var>bool</var> <code>r_egg_shellcode</code>(<var>REgg *egg</var>, <var>const char *name</var>)</p>
<p>Generates shellcode using a specific shellcode template.</p> <h2>PATCHING</h2>
<p>Binary patching helpers to apply small modifications to the compiled output (bytes, words, qwords). The CLI uses these to apply user-specified patches before finalizing output. <var>bool</var> <code>r_egg_patch</code>(<var>REgg *egg</var>, <var>int off</var>, <var>const ut8 *b</var>, <var>int l</var>)</p>
<p>Patches the compiled binary at the specified offset. Use `-1` for append.</p> <h2>PLUGINS</h2>
<p>The plugin framework used to extend r_egg with shellcode generators and encoders. Hosts discover and register plugin implementations which are then invoked during compilation or encoding phases. <var>bool</var> <code>r_egg_plugin_add</code>(<var>REgg *a</var>, <var>REggPlugin *plugin</var>)</p>
<p>Adds an egg plugin (encoder or shellcode generator).</p>
<p><var>bool</var> <code>r_egg_plugin_remove</code>(<var>REgg *a</var>, <var>REggPlugin *plugin</var>)</p>
<p>Removes an egg plugin.</p> <h2>OPTIONS</h2>
<p>Key/value configuration used to control compilation and encoding behavior (selected encoder, padding, chosen shellcode template and auxiliary keys used by plugins). <var>void</var> <code>r_egg_option_set</code>(<var>REgg *egg</var>, <var>const char *k</var>, <var>const char *v</var>)</p>
<p>Sets an option for the egg context.</p>
<p><var>char *</var> <code>r_egg_option_get</code>(<var>REgg *egg</var>, <var>const char *k</var>)</p>
<p>Gets an option value from the egg context.</p> <h2>INCLUDES</h2>
<p>Include helpers to load files or strings (for example C headers or inline code) referenced by egg source. Also contains helpers to manage include search paths used by the preprocessor. <var>bool</var> <code>r_egg_include</code>(<var>REgg *egg</var>, <var>const char *file</var>, <var>int format</var>)</p>
<p>Includes a file in the egg compilation.</p>
<p><var>bool</var> <code>r_egg_include_str</code>(<var>REgg *egg</var>, <var>const char *arg</var>)</p>
<p>Includes a string in the egg compilation.</p>
<p><var>void</var> <code>r_egg_lang_include_path</code>(<var>REgg *egg</var>, <var>const char *path</var>)</p>
<p>Adds an include path used by the egg preprocessor.</p>
<p><var>void</var> <code>r_egg_lang_include_init</code>(<var>REgg *egg</var>)</p>
<p>Initializes include-related state (called at setup time by hosts).</p> <h2>FINALIZATION</h2>
<p>Finalizers and convenience helpers called after compilation to finish transformations, apply padding/encoders and release temporary resources. <var>void</var> <code>r_egg_finalize</code>(<var>REgg *egg</var>)</p>
<p>Finalizes the egg compilation process.</p>
<p><var>void</var> <code>r_egg_printf</code>(<var>REgg *egg</var>, <var>const char *fmt</var>, <var>...</var>)</p>
<p>Printf-style helper to append formatted text to the current egg output (used by emitters/plugins during code generation).</p>
<p><var>void</var> <code>r_egg_option_set</code>(<var>REgg *egg</var>, <var>const char *k</var>, <var>const char *v</var>)</p>
<p>Helper noted above; kept here to emphasize lifecycle usage by frontends.</p> <h2>EXAMPLES</h2>
<p>Basic shellcode generation:</p> <pre>REgg *egg = r_egg_new();
r_egg_setup(egg, &quot;x86&quot;, 32, 0, &quot;linux&quot;);
r_egg_load(egg, &quot;write(1,
r_egg_compile(egg);
r_egg_assemble(egg);
RBuffer *bin = r_egg_get_bin(egg);</pre> <p>Using syscalls:</p> <pre>r_egg_syscall(egg, &quot;exit&quot;, 0);</pre> <p>Adding raw code:</p> <pre>ut8 code[] = {0x90, 0x90}; // NOP NOP
r_egg_raw(egg, code, 2);</pre> <h2>SEE ALSO</h2>
<p>r_asm(3), r_syscall(3)</p>
