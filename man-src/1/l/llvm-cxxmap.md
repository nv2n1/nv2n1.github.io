---
title: "llvm-cxxmap(1)"
name: "llvm-cxxmap"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-cxxmap/"
description: "llvm-cxxmap – Mangled name remapping tool"
---

<p>llvm-cxxmap – Mangled name remapping tool</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-cxxmap [options] symbol-file-1
    symbol-file-2</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llvm-cxxmap</b> tool performs fuzzy matching of C++ mangled names, based on a file describing name components that should be considered equivalent.</p>
<p>The symbol files should contain a list of C++ mangled names (one per line). Blank lines and lines starting with <b>#</b> are ignored. The output is a list of pairs of equivalent symbols, one per line, of the form</p> 
<pre>&lt;symbol-1&gt; &lt;symbol-2&gt;
</pre>
<p>where <b>&lt;symbol-1&gt;</b> is a symbol from <i>symbol-file-1</i> and <b>&lt;symbol-2&gt;</b> is a symbol from <i>symbol-file-2</i>. Mappings for which the two symbols are identical are omitted.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-remapping-file=file, -r=file</b></dt> 
<dd>Specify a file containing a list of equivalence rules that should be used to determine whether two symbols are equivalent. Required. See REMAPPING FILE.</dd>
</dl><dl> 
<dt><b>-output=file, -o=file</b></dt> 
<dd>Specify a file to write the list of matched names to. If unspecified, the list will be written to stdout.</dd>
</dl><dl> 
<dt><b>-Wambiguous</b></dt> 
<dd>Produce a warning if there are multiple equivalent (but distinct) symbols in <i>symbol-file-2</i>.</dd>
</dl><dl> 
<dt><b>-Wincomplete</b></dt> 
<dd>Produce a warning if <i>symbol-file-1</i> contains a symbol for which there is no equivalent symbol in <i>symbol-file-2</i>.</dd>
</dl><h2>REMAPPING FILE</h2>
<p>The remapping file is a text file containing lines of the form</p> 
<pre>fragmentkind fragment1 fragment2
</pre>
<p>where <b>fragmentkind</b> is one of <b>name</b>, <b>type</b>, or <b>encoding</b>, indicating whether the following mangled name fragments are &lt;name &lt;http://itanium-cxx-abi.github.io/cxx-abi/abi.html#mangle.name&gt;&gt;s, &lt;type &lt;http://itanium-cxx-abi.github.io/cxx-abi/abi.html#mangle.type&gt;&gt;s, or &lt;encoding &lt;http://itanium-cxx-abi.github.io/cxx-abi/abi.html#mangle.encoding&gt;&gt;s, respectively. Blank lines and lines starting with <b>#</b> are ignored.</p>
<p>Unmangled C names can be expressed as an <b>encoding</b> that is a (length-prefixed) &lt;source-name &lt;http://itanium-cxx-abi.github.io/cxx-abi/abi.html#mangle.source-name&gt;&gt;:</p> 
<pre># C function &quot;void foo_bar()&quot; is remapped to C++ function &quot;void foo::bar()&quot;.
encoding 7foo_bar _Z3foo3barv
</pre>
<p>For convenience, built-in &lt;substitution&gt;s such as <b>St</b> and <b>Ss</b> are accepted as &lt;name&gt;s (even though they technically are not &lt;name&gt;s).</p>
<p>For example, to specify that <b>absl::string_view</b> and <b>std::string_view</b> should be treated as equivalent, the following remapping file could be used:</p> 
<pre># absl::string_view is considered equivalent to std::string_view
type N4absl11string_viewE St17basic_string_viewIcSt11char_traitsIcEE
# std:: might be std::__1:: in libc++ or std::__cxx11:: in libstdc++
name St St3__1
name St St7__cxx11
</pre>
<p><b>Note:</b></p> <p>Symbol remapping is currently only supported for C++ mangled names following the Itanium C++ ABI mangling scheme. This covers all C++ targets supported by Clang other than Windows targets.</p><h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
