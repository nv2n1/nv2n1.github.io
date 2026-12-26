---
title: "llvm-addr2line(1)"
name: "llvm-addr2line"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-addr2line/"
description: "llvm-addr2line – a drop-in replacement for addr2line"
---

<p>llvm-addr2line – a drop-in replacement for addr2line</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-addr2line [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-addr2line</b> is an alias for the <b>llvm-symbolizer(1) &lt;llvm-symbolizer.html&gt;</b> tool with different defaults. The goal is to make it a drop-in replacement for GNU’s <b>addr2line</b>.</p>
<p>Here are some of those differences:</p> <ul> <li><b>llvm-addr2line</b> interprets all addresses as hexadecimal and ignores an optional <b>0x</b> prefix, whereas <b>llvm-symbolizer</b> attempts to determine the base from the literal’s prefix and defaults to decimal if there is no prefix.</li> <li><b>llvm-addr2line</b> defaults not to print function names. Use -f &lt;llvm-symbolizer.html#llvm-symbolizer-opt-f&gt; to enable that.</li> <li><b>llvm-addr2line</b> defaults not to demangle function names. Use -C &lt;llvm-symbolizer.html#llvm-symbolizer-opt-c&gt; to switch the demangling on.</li> <li><b>llvm-addr2line</b> defaults not to print inlined frames. Use -i &lt;llvm-symbolizer.html#llvm-symbolizer-opt-i&gt; to show inlined frames for a source code location in an inlined function.</li> <li><b>llvm-addr2line</b> uses –output-style=GNU &lt;llvm-symbolizer.html#llvm-symbolizer-opt-output-style&gt; by default.</li> <li><b>llvm-addr2line</b> parses options from the environment variable <b>LLVM_ADDR2LINE_OPTS</b> instead of from <b>LLVM_SYMBOLIZER_OPTS</b>.</li> <li><b>llvm-addr2line</b> accepts an address with a ‘+’ prefix, e.g. <i>+0x00777fff</i>. This is treated as a symbol name by <b>llvm-symbolizer</b>.</li>
</ul><h2>SEE ALSO</h2>
<p><b>llvm-symbolizer(1) &lt;llvm-symbolizer.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
