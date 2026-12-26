---
title: "llvm-lib(1)"
name: "llvm-lib"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-lib/"
description: "llvm-lib – LLVM lib.exe compatible library tool"
---

<p>llvm-lib – LLVM lib.exe compatible library tool</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-lib [/libpath:&lt;path&gt;] [/out:&lt;output&gt;]
    [/llvmlibthin] [/ignore] [/machine] [/nologo] [files…]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llvm-lib</b> command is intended to be a <b>lib.exe</b> compatible tool. See &lt;https://msdn.microsoft.com/en-us/library/7ykb2k5f&gt; for the general description.</p>
<p><b>llvm-lib</b> has the following extensions:</p> <ul> <li>Bitcode files in symbol tables. <b>llvm-lib</b> includes symbols from both bitcode files and regular object files in the symbol table.</li> <li>Creating thin archives. The /llvmlibthin option causes <b>llvm-lib</b> to create thin archive that contain only the symbol table and the header for the various members. These files are much smaller, but are not compatible with link.exe (lld can handle them).</li>
</ul><h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
