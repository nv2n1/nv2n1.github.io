---

title: "x86_64-w64-mingw32-nm(1)"
name: "x86_64-w64-mingw32-nm"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x86_64-w64-mingw32-nm/"
description: "nm – list symbols from object files"
---

<p> nm &#8211; list symbols from object files </p>
<h2>SYNOPSIS</h2>
<p> nm [<code>-A</code>|<code>-o</code>|<code>--print-file-name</code>] [<code>-a</code>|<code>--debug-syms</code>]<br/>
[<code>-B</code>|<code>--format=bsd</code>]&nbsp;[<code>-C</code>|<code>--demangle</code>[=<i>style</i>]]<br/>
[<code>-D</code>|<code>--dynamic</code>]&nbsp;[<code>-f</code><i>format</i>|<code>--format=</code><i>format</i>]<br/>
[<code>-g</code>|<code>--extern-only</code>]&nbsp;[<code>-h</code>|<code>--help</code>]<br/>
[<code>-l</code>|<code>--line-numbers</code>]&nbsp;[<code>-n</code>|<code>-v</code>|<code>--numeric-sort</code>]<br/>
[<code>-P</code>|<code>--portability</code>]&nbsp;[<code>-p</code>|<code>--no-sort</code>]<br/>
[<code>-r</code>|<code>--reverse-sort</code>]&nbsp;[<code>-S</code>|<code>--print-size</code>]<br/>
[<code>-s</code>|<code>--print-armap</code>]&nbsp;[<code>-t</code>&nbsp;<i>radix</i>|<code>--radix=</code><i>radix</i>]<br/>
[<code>-u</code>|<code>--undefined-only</code>]&nbsp;[<code>-V</code>|<code>--version</code>]<br/>
[<code>-X 32_64</code>]&nbsp;[<code>--defined-only</code>]&nbsp;[<code>--no-demangle</code>]<br/>
[<code>--plugin</code>&nbsp;<i>name</i>]&nbsp;[<code>--size-sort</code>]&nbsp;[<code>--special-syms</code>]<br/>
[<code>--synthetic</code>]&nbsp;[<code>--target=</code><i>bfdname</i>]<br/>
[<i>objfile</i>&#8230;]</p>
<h2>DESCRIPTION</h2>
<p> GNU <code>nm</code> lists the symbols from object files <i>objfile</i>&#8230;. If no object files are listed as arguments, <code>nm</code> assumes the file <i>a.out</i>. </p>
<p> For each symbol, <code>nm</code> shows:</p>
<dl>
<dt>&bull;</dt>
<dd> The symbol value, in the radix selected by options (see below), or hexadecimal by default.</dd>
<dt>&bull;</dt>
<dd> The symbol type. At least the following types are used; others are, as well, depending on the object file format. If lowercase, the symbol is usually local; if uppercase, the symbol is global (external). There are however a few lowercase symbols that are shown for special global symbols (<tt>&quot;u&quot;</tt>, <tt>&quot;v&quot;</tt> and <tt>&quot;w&quot;</tt>).</dd>
<dl>
<dl>
<dt>&quot;A&quot;</dt>
<dd> The symbol&#8217;s value is absolute, and will not be changed by further linking.</dd>
<dt>&quot;B&quot;</dt>
<dt>&quot;b&quot;</dt>
<dd> The symbol is in the uninitialized data section (known as BSS).</dd>
<dt>&quot;C&quot;</dt>
<dd> The symbol is common. Common symbols are uninitialized data. When linking, multiple common symbols may appear with the same name. If the symbol is defined anywhere, the common symbols are treated as undefined references.</dd>
<dt>&quot;D&quot;</dt>
<dt>&quot;d&quot;</dt>
<dd> The symbol is in the initialized data section.</dd>
<dt>&quot;G&quot;</dt>
<dt>&quot;g&quot;</dt>
<dd> The symbol is in an initialized data section for small objects. Some object file formats permit more efficient access to small data objects, such as a global int variable as opposed to a large global array.</dd>
<dt>&quot;i&quot;</dt>
<dd> For PE format files this indicates that the symbol is in a section specific to the implementation of DLLs. For ELF format files this indicates that the symbol is an indirect function. This is a GNU extension to the standard set of ELF symbol types. It indicates a symbol which if referenced by a relocation does not evaluate to its address, but instead must be invoked at runtime. The runtime execution will then return the value to be used in the relocation.</dd>
<dt>&quot;I&quot;</dt>
<dd> The symbol is an indirect reference to another symbol.</dd>
<dt>&quot;N&quot;</dt>
<dd> The symbol is a debugging symbol.</dd>
<dt>&quot;p&quot;</dt>
<dd> The symbols is in a stack unwind section.</dd>
<dt>&quot;R&quot;</dt>
<dt>&quot;r&quot;</dt>
<dd> The symbol is in a read only data section.</dd>
<dt>&quot;S&quot;</dt>
<dt>&quot;s&quot;</dt>
<dd> The symbol is in an uninitialized data section for small objects.</dd>
<dt>&quot;T&quot;</dt>
<dt>&quot;t&quot;</dt>
<dd> The symbol is in the text (code) section.</dd>
<dt>&quot;U&quot;</dt>
<dd> The symbol is undefined.</dd>
<dt>&quot;u&quot;</dt>
<dd> The symbol is a unique global symbol. This is a GNU extension to the standard set of ELF symbol bindings. For such a symbol the dynamic linker will make sure that in the entire process there is just one symbol with this name and type in use.</dd>
<dt>&quot;V&quot;</dt>
<dt>&quot;v&quot;</dt>
<dd> The symbol is a weak object. When a weak defined symbol is linked with a normal defined symbol, the normal defined symbol is used with no error. When a weak undefined symbol is linked and the symbol is not defined, the value of the weak symbol becomes zero with no error. On some systems, uppercase indicates that a default value has been specified.</dd>
<dt>&quot;W&quot;</dt>
<dt>&quot;w&quot;</dt>
<dd> The symbol is a weak symbol that has not been specifically tagged as a weak object symbol. When a weak defined symbol is linked with a normal defined symbol, the normal defined symbol is used with no error. When a weak undefined symbol is linked and the symbol is not defined, the value of the symbol is determined in a system-specific manner without error. On some systems, uppercase indicates that a default value has been specified.</dd>
<dt>&quot;-&quot;</dt>
<dd> The symbol is a stabs symbol in an a.out object file. In this case, the next values printed are the stabs other field, the stabs desc field, and the stab type. Stabs symbols are used to hold debugging information.</dd>
<dt>&quot;?&quot;</dt>
<dd> The symbol type is unknown, or object file format specific.</dd></dl>
</dl>
<dl>
</dl>
<dt>&bull;</dt>
<dd> The symbol name.</dd></dl>
<h2>OPTIONS</h2>
<p> The long and short forms of options, shown here as alternatives, are equivalent.</p>
<dl>
<dt><code>-A</code></dt>
<dt><code>-o</code></dt>
<dt><code>--print-file-name</code></dt>
<dd> Precede each symbol by the name of the input file (or archive member) in which it was found, rather than identifying the input file once only, before all of its symbols.</dd>
<dt><code>-a</code></dt>
<dt><code>--debug-syms</code></dt>
<dd> Display all symbols, even debugger-only symbols; normally these are not listed.</dd>
<dt><code>-B</code></dt>
<dd> The same as <code>--format=bsd</code> (for compatibility with the MIPS <code>nm</code>).</dd>
<dt><code>-C</code></dt>
<dt><code>--demangle[=</code><i>style</i><code>]</code></dt>
<dd> Decode (<i>demangle</i>) low-level symbol names into user-level names. Besides removing any initial underscore prepended by the system, this makes C++ function names readable. Different compilers have different mangling styles. The optional demangling style argument can be used to choose an appropriate demangling style for your compiler.</dd>
<dt><code>--no-demangle</code></dt>
<dd> Do not demangle low-level symbol names. This is the default.</dd>
<dt><code>-D</code></dt>
<dt><code>--dynamic</code></dt>
<dd> Display the dynamic symbols rather than the normal symbols. This is only meaningful for dynamic objects, such as certain types of shared libraries.</dd>
<dt><code>-f</code> <i>format</i></dt>
<dt><code>--format=</code><i>format</i></dt>
<dd> Use the output format <i>format</i>, which can be <tt>&quot;bsd&quot;</tt>, <tt>&quot;sysv&quot;</tt>, or <tt>&quot;posix&quot;</tt>. The default is <tt>&quot;bsd&quot;</tt>. Only the first character of <i>format</i> is significant; it can be either upper or lower case.</dd>
<dt><code>-g</code></dt>
<dt><code>--extern-only</code></dt>
<dd> Display only external symbols.</dd>
<dt><code>-h</code></dt>
<dt><code>--help</code></dt>
<dd> Show a summary of the options to <code>nm</code> and exit.</dd>
<dt><code>-l</code></dt>
<dt><code>--line-numbers</code></dt>
<dd> For each symbol, use debugging information to try to find a filename and line number. For a defined symbol, look for the line number of the address of the symbol. For an undefined symbol, look for the line number of a relocation entry which refers to the symbol. If line number information can be found, print it after the other symbol information.</dd>
<dt><code>-n</code></dt>
<dt><code>-v</code></dt>
<dt><code>--numeric-sort</code></dt>
<dd> Sort symbols numerically by their addresses, rather than alphabetically by their names.</dd>
<dt><code>-p</code></dt>
<dt><code>--no-sort</code></dt>
<dd> Do not bother to sort the symbols in any order; print them in the order encountered.</dd>
<dt><code>-P</code></dt>
<dt><code>--portability</code></dt>
<dd> Use the POSIX.2 standard output format instead of the default format. Equivalent to <code>-f posix</code>.</dd>
<dt><code>-r</code></dt>
<dt><code>--reverse-sort</code></dt>
<dd> Reverse the order of the sort (whether numeric or alphabetic); let the last come first.</dd>
<dt><code>-S</code></dt>
<dt><code>--print-size</code></dt>
<dd> Print both value and size of defined symbols for the <tt>&quot;bsd&quot;</tt> output style. This option has no effect for object formats that do not record symbol sizes, unless <code>--size-sort</code> is also used in which case a calculated size is displayed.</dd>
<dt><code>-s</code></dt>
<dt><code>--print-armap</code></dt>
<dd> When listing symbols from archive members, include the index: a mapping (stored in the archive by <code>ar</code> or <code>ranlib</code>) of which modules contain definitions for which names.</dd>
<dt><code>-t</code> <i>radix</i></dt>
<dt><code>--radix=</code><i>radix</i></dt>
<dd> Use <i>radix</i> as the radix for printing the symbol values. It must be <code>d</code> for decimal, <code>o</code> for octal, or <code>x</code> for hexadecimal.</dd>
<dt><code>-u</code></dt>
<dt><code>--undefined-only</code></dt>
<dd> Display only undefined symbols (those external to each object file).</dd>
<dt><code>-V</code></dt>
<dt><code>--version</code></dt>
<dd> Show the version number of <code>nm</code> and exit.</dd>
<dt><code>-X</code></dt>
<dd> This option is ignored for compatibility with the AIX version of <code>nm</code>. It takes one parameter which must be the string <code>32_64</code>. The default mode of AIX <code>nm</code> corresponds to <code>-X 32</code>, which is not supported by GNU <code>nm</code>.</dd>
<dt><code>--defined-only</code></dt>
<dd> Display only defined symbols for each object file.</dd>
<dt><code>--plugin</code> <i>name</i></dt>
<dd> Load the plugin called <i>name</i> to add support for extra target types. This option is only available if the toolchain has been built with plugin support enabled.</dd>
<dt><code>--size-sort</code></dt>
<dd> Sort symbols by size. The size is computed as the difference between the value of the symbol and the value of the symbol with the next higher value. If the <tt>&quot;bsd&quot;</tt> output format is used the size of the symbol is printed, rather than the value, and <code>-S</code> must be used in order both size and value to be printed.</dd>
<dt><code>--special-syms</code></dt>
<dd> Display symbols which have a target-specific special meaning. These symbols are usually used by the target for some special processing and are not normally helpful when included in the normal symbol lists. For example for ARM targets this option would skip the mapping symbols used to mark transitions between ARM code, THUMB code and data.</dd>
<dt><code>--synthetic</code></dt>
<dd> Include synthetic symbols in the output. These are special symbols created by the linker for various purposes. They are not shown by default since they are not part of the binary&#8217;s original source code.</dd>
<dt><code>--target=</code><i>bfdname</i></dt>
<dd> Specify an object code format other than your system&#8217;s default format.</dd>
<dt><code>@</code><i>file</i></dt>
<dd> Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. </dd>
<p> Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</dl>
<h2>SEE ALSO</h2>
<p> <i><a href="/docs/linux/man/1-ar/">ar</a></i>(1), <i><a href="/docs/linux/man/1-objdump/">objdump</a></i>(1), <i><a href="/docs/linux/man/1-ranlib/">ranlib</a></i>(1), and the Info entries for <i>binutils</i>.</p>
<h2>COPYRIGHT</h2>
<p> Copyright (c) 1991-2014 Free Software Foundation, Inc. </p>
<p> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &#8220;GNU Free Documentation License&#8221;. </p>
