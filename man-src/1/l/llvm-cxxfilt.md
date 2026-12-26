---
title: "llvm-cxxfilt(1)"
name: "llvm-cxxfilt"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-cxxfilt/"
description: "llvm-cxxfilt – LLVM symbol name demangler"
---

<p>llvm-cxxfilt – LLVM symbol name demangler</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-cxxfilt [options] [mangled
    names…]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-cxxfilt</b> is a symbol demangler that can be used as a replacement for the GNU <b>c++filt</b> tool. It takes a series of symbol names and prints their demangled form on the standard output stream. If a name cannot be demangled, it is simply printed as is.</p>
<p>If no names are specified on the command-line, names are read interactively from the standard input stream. When reading names from standard input, each input line is split on characters that are not part of valid Itanium name manglings, i.e. characters that are not alphanumeric, ‘.’, ‘$’, or ‘_’. Separators between names are copied to the output as is.</p> <h2>EXAMPLE</h2> 
<pre>$ llvm-cxxfilt _Z3foov _Z3bari not_mangled
foo()
bar(int)
not_mangled
$ cat input.txt
| _Z3foov *** _Z3bari *** not_mangled |
$ llvm-cxxfilt &lt; input.txt
| foo() *** bar(int) *** not_mangled |
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>--format=&lt;value&gt;, -s</b></dt> 
<dd>Mangling scheme to assume. Valid values are <b>auto</b> (default, auto-detect the style) and <b>gnu</b> (assume GNU/Itanium style).</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>Print a summary of command line options.</dd>
</dl><dl> 
<dt><b>--no-params, -p</b></dt> 
<dd>Do not demangle function parameters or return types.</dd>
</dl><dl> 
<dt><b>--no-strip-underscore, -n</b></dt> 
<dd>Do not strip a leading underscore. This is the default for all platforms.</dd>
</dl><dl> 
<dt><b>--quote</b></dt> 
<dd>Add <i>“</i> <i>“</i> around demangled names. Do not quote already quoted names.</dd>
</dl><dl> 
<dt><b>--strip-underscore, -_</b></dt> 
<dd>Strip a single leading underscore, if present, from each input name before demangling.</dd>
</dl><dl> 
<dt><b>--types, -t</b></dt> 
<dd>Attempt to demangle names as type names as well as symbol names.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Display the version of the <b>llvm-cxxfilt</b> executable.</dd>
</dl><dl> 
<dt><b>@&lt;FILE&gt;</b></dt> 
<dd>Read command-line options from response file <i>&lt;FILE&gt;</i>.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-cxxfilt</b> returns 0 unless it encounters a usage error, in which case a non-zero exit code is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-llvm-nm/">llvm-nm</a>(1) &lt;llvm-nm.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
