---

title: "nm(1)"
name: "nm"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nm/"
description: "nm – list symbols from object files"
---

<p>nm – list symbols from object files</p> <h2>SYNOPSIS</h2>
<pre><code>nm [-A|-o|--print-file-name]
  
   [-a|--debug-syms]
  
   [-B|--format=bsd]
  
   [-C|--demangle[=style]]
  
   [-D|--dynamic]
  
   [-fformat|--format=format]
  
   [-g|--extern-only]
  
   [-h|--help]
  
   [--ifunc-chars=CHARS]
  
   [-j|--format=just-symbols]
  
   [-l|--line-numbers] [--inlines]
  
   [-n|-v|--numeric-sort]
  
   [-P|--portability]
  
   [-p|--no-sort]
  
   [-r|--reverse-sort]
  
   [-S|--print-size]
  
   [-s|--print-armap]
  
   [-t radix|--radix=radix]
  
   [-u|--undefined-only]
  
   [-U|--defined-only]
  
   [-V|--version]
  
   [-W|--no-weak]
  
   [-X 32_64]
  
   [--no-demangle]
  
   [--no-recurse-limit|--recurse-limit]]
  
   [--plugin name]
  
   [--size-sort]
  
   [--special-syms]
  
   [--synthetic]
  
   [--target=bfdname]
  
   [--unicode=method]
  
   [--with-symbol-versions]
  
   [--without-symbol-versions]
  
   [objfile...]</code></pre><h2>DESCRIPTION</h2>
<p>GNU <b>nm</b> lists the symbols from object files <i>objfile</i>.... If no object files are listed as arguments, <b>nm</b> assumes the file <i>a.out</i>.</p>
<p>For each symbol, <b>nm</b> shows:</p>
<ul> <li>The symbol value, in the radix selected by options (see below), or hexadecimal by default.</li> <li>The symbol type. At least the following types are used; others are, as well, depending on the object file format. If lowercase, the symbol is usually local; if uppercase, the symbol is global (external). There are however a few lowercase symbols that are shown for special global symbols (&quot;u&quot;, &quot;v&quot; and &quot;w&quot;).</li>
</ul> <dl> 
<dt>&quot;A&quot;</dt> 
<dd>The symbol's value is absolute, and will not be changed by further linking.</dd> 
<dt>&quot;B&quot;</dt> 
 
<dt>&quot;b&quot;</dt> 
<dd>The symbol is in the BSS data section. This section typically contains zero-initialized or uninitialized data, although the exact behavior is system dependent.</dd> 
<dt>&quot;C&quot;</dt> 
 
<dt>&quot;c&quot;</dt> 
<dd>The symbol is common. Common symbols are uninitialized data. When linking, multiple common symbols may appear with the same name. If the symbol is defined anywhere, the common symbols are treated as undefined references. The lower case <i>c</i> character is used when the symbol is in a special section for small commons.</dd> 
<dt>&quot;D&quot;</dt> 
 
<dt>&quot;d&quot;</dt> 
<dd>The symbol is in the initialized data section.</dd> 
<dt>&quot;G&quot;</dt> 
 
<dt>&quot;g&quot;</dt> 
<dd>The symbol is in an initialized data section for small objects. Some object file formats permit more efficient access to small data objects, such as a global int variable as opposed to a large global array.</dd> 
<dt>&quot;i&quot;</dt> 
<dd>For PE format files this indicates that the symbol is in a section specific to the implementation of DLLs. <p>For ELF format files this indicates that the symbol is an indirect function. This is a GNU extension to the standard set of ELF symbol types. It indicates a symbol which if referenced by a relocation does not evaluate to its address, but instead must be invoked at runtime. The runtime execution will then return the value to be used in the relocation.</p> <p>Note - the actual symbols display for GNU indirect symbols is controlled by the <b>--ifunc-chars</b> command line option. If this option has been provided then the first character in the string will be used for global indirect function symbols. If the string contains a second character then that will be used for local indirect function symbols.</p> </dd> 
<dt>&quot;I&quot;</dt> 
<dd>The symbol is an indirect reference to another symbol.</dd> 
<dt>&quot;N&quot;</dt> 
<dd>The symbol is a debugging symbol.</dd> 
<dt>&quot;n&quot;</dt> 
<dd>The symbol is in a non-data, non-code, non-debug read-only section.</dd> 
<dt>&quot;p&quot;</dt> 
<dd>The symbol is in a stack unwind section.</dd> 
<dt>&quot;R&quot;</dt> 
 
<dt>&quot;r&quot;</dt> 
<dd>The symbol is in a read only data section.</dd> 
<dt>&quot;S&quot;</dt> 
 
<dt>&quot;s&quot;</dt> 
<dd>The symbol is in an uninitialized or zero-initialized data section for small objects.</dd> 
<dt>&quot;T&quot;</dt> 
 
<dt>&quot;t&quot;</dt> 
<dd>The symbol is in the text (code) section.</dd> 
<dt>&quot;U&quot;</dt> 
<dd>The symbol is undefined.</dd> 
<dt>&quot;u&quot;</dt> 
<dd>The symbol is a unique global symbol. This is a GNU extension to the standard set of ELF symbol bindings. For such a symbol the dynamic linker will make sure that in the entire process there is just one symbol with this name and type in use.</dd> 
<dt>&quot;V&quot;</dt> 
 
<dt>&quot;v&quot;</dt> 
<dd>The symbol is a weak object. When a weak defined symbol is linked with a normal defined symbol, the normal defined symbol is used with no error. When a weak undefined symbol is linked and the symbol is not defined, the value of the weak symbol becomes zero with no error. On some systems, uppercase indicates that a default value has been specified.</dd> 
<dt>&quot;W&quot;</dt> 
 
<dt>&quot;w&quot;</dt> 
<dd>The symbol is a weak symbol that has not been specifically tagged as a weak object symbol. When a weak defined symbol is linked with a normal defined symbol, the normal defined symbol is used with no error. When a weak undefined symbol is linked and the symbol is not defined, the value of the symbol is determined in a system-specific manner without error. On some systems, uppercase indicates that a default value has been specified.</dd> 
<dt>&quot;-&quot;</dt> 
<dd>The symbol is a stabs symbol in an a.out object file. In this case, the next values printed are the stabs other field, the stabs desc field, and the stab type. Stabs symbols are used to hold debugging information.</dd> 
<dt>&quot;?&quot;</dt> 
<dd>The symbol type is unknown, or object file format specific.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>The symbol name. If a symbol has version information associated with it, then the version information is displayed as well. If the versioned symbol is undefined or hidden from linker, the version string is displayed as a suffix to the symbol name, preceded by an @ character. For example <b>foo@VER_1</b>. If the version is the default version to be used when resolving unversioned references to the symbol, then it is displayed as a suffix preceded by two @ characters. For example <b>foo@@VER_2</b>.</dd>
</dl> <h2>OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent.</p>
<dl> 
<dt><b>-A</b></dt> 
 
<dt><b>-o</b></dt> 
 
<dt><b>--print-file-name</b></dt> 
<dd>Precede each symbol by the name of the input file (or archive member) in which it was found, rather than identifying the input file once only, before all of its symbols.</dd> 
<dt><b>-a</b></dt> 
 
<dt><b>--debug-syms</b></dt> 
<dd>Display all symbols, even debugger-only symbols; normally these are not listed.</dd> 
<dt><b>-B</b></dt> 
<dd>The same as <b>--format=bsd</b> (for compatibility with the MIPS <b>nm</b>).</dd> 
<dt><b>-C</b></dt> 
 
<dt><b>--demangle[=</b><i>style</i><b>]</b></dt> 
<dd>Decode (<i>demangle</i>) low-level symbol names into user-level names. Besides removing any initial underscore prepended by the system, this makes C++ function names readable. Different compilers have different mangling styles. The optional demangling style argument can be used to choose an appropriate demangling style for your compiler.</dd> 
<dt><b>--no-demangle</b></dt> 
<dd>Do not demangle low-level symbol names. This is the default.</dd> 
<dt><b>--recurse-limit</b></dt> 
 
<dt><b>--no-recurse-limit</b></dt> 
 
<dt><b>--recursion-limit</b></dt> 
 
<dt><b>--no-recursion-limit</b></dt> 
<dd>Enables or disables a limit on the amount of recursion performed whilst demangling strings. Since the name mangling formats allow for an infinite level of recursion it is possible to create strings whose decoding will exhaust the amount of stack space available on the host machine, triggering a memory fault. The limit tries to prevent this from happening by restricting recursion to 2048 levels of nesting. <p>The default is for this limit to be enabled, but disabling it may be necessary in order to demangle truly complicated names. Note however that if the recursion limit is disabled then stack exhaustion is possible and any bug reports about such an event will be rejected.</p> </dd> 
<dt><b>-D</b></dt> 
 
<dt><b>--dynamic</b></dt> 
<dd>Display the dynamic symbols rather than the normal symbols. This is only meaningful for dynamic objects, such as certain types of shared libraries.</dd> 
<dt><b>-f</b> <i>format</i></dt> 
 
<dt><b>--format=</b><i>format</i></dt> 
<dd>Use the output format <i>format</i>, which can be &quot;bsd&quot;, &quot;sysv&quot;, &quot;posix&quot; or &quot;just-symbols&quot;. The default is &quot;bsd&quot;. Only the first character of <i>format</i> is significant; it can be either upper or lower case.</dd> 
<dt><b>-g</b></dt> 
 
<dt><b>--extern-only</b></dt> 
<dd>Display only external symbols.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Show a summary of the options to <b>nm</b> and exit.</dd> 
<dt><b>--ifunc-chars=</b><i>CHARS</i></dt> 
<dd>When display GNU indirect function symbols <b>nm</b> will default to using the &quot;i&quot; character for both local indirect functions and global indirect functions. The <b>--ifunc-chars</b> option allows the user to specify a string containing one or two characters. The first character will be used for global indirect function symbols and the second character, if present, will be used for local indirect function symbols.</dd> 
<dt><b>-j</b></dt> 
<dd>The same as <b>--format=just-symbols</b>.</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--line-numbers</b></dt> 
<dd>For each symbol, use debugging information to try to find a filename and line number. For a defined symbol, look for the line number of the address of the symbol. For an undefined symbol, look for the line number of a relocation entry which refers to the symbol. If line number information can be found, print it after the other symbol information.</dd> 
<dt><b>--inlines</b></dt> 
<dd>When option <b>-l</b> is active, if the address belongs to a function that was inlined, then this option causes the source information for all enclosing scopes back to the first non-inlined function to be printed as well. For example, if &quot;main&quot; inlines &quot;callee1&quot; which inlines &quot;callee2&quot;, and address is from &quot;callee2&quot;, the source information for &quot;callee1&quot; and &quot;main&quot; will also be printed.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>-v</b></dt> 
 
<dt><b>--numeric-sort</b></dt> 
<dd>Sort symbols numerically by their addresses, rather than alphabetically by their names.</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--no-sort</b></dt> 
<dd>Do not bother to sort the symbols in any order; print them in the order encountered.</dd> 
<dt><b>-P</b></dt> 
 
<dt><b>--portability</b></dt> 
<dd>Use the POSIX.2 standard output format instead of the default format. Equivalent to <b>-f posix</b>.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--reverse-sort</b></dt> 
<dd>Reverse the order of the sort (whether numeric or alphabetic); let the last come first.</dd> 
<dt><b>-S</b></dt> 
 
<dt><b>--print-size</b></dt> 
<dd>Print both value and size of defined symbols for the &quot;bsd&quot; output style. This option has no effect for object formats that do not record symbol sizes, unless <b>--size-sort</b> is also used in which case a calculated size is displayed.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--print-armap</b></dt> 
<dd>When listing symbols from archive members, include the index: a mapping (stored in the archive by <b>ar</b> or <b>ranlib</b>) of which modules contain definitions for which names.</dd> 
<dt><b>-t</b> <i>radix</i></dt> 
 
<dt><b>--radix=</b><i>radix</i></dt> 
<dd>Use <i>radix</i> as the radix for printing the symbol values. It must be <b>d</b> for decimal, <b>o</b> for octal, or <b>x</b> for hexadecimal.</dd> 
<dt><b>-u</b></dt> 
 
<dt><b>--undefined-only</b></dt> 
<dd>Display only undefined symbols (those external to each object file). By default both defined and undefined symbols are displayed.</dd> 
<dt><b>-U</b></dt> 
 
<dt><b>--defined-only</b></dt> 
<dd>Display only defined symbols for each object file. By default both defined and undefined symbols are displayed.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Show the version number of <b>nm</b> and exit.</dd> 
<dt><b>-X</b></dt> 
<dd>This option is ignored for compatibility with the AIX version of <b>nm</b>. It takes one parameter which must be the string <b>32_64</b>. The default mode of AIX <b>nm</b> corresponds to <b>-X 32</b>, which is not supported by GNU <b>nm</b>.</dd> 
<dt><b>--plugin</b> <i>name</i></dt> 
<dd>Load the plugin called <i>name</i> to add support for extra target types. This option is only available if the toolchain has been built with plugin support enabled. <p>If <b>--plugin</b> is not provided, but plugin support has been enabled then <b>nm</b> iterates over the files in <i>${libdir}/bfd-plugins</i> in alphabetic order and the first plugin that claims the object in question is used.</p> <p>Please note that this plugin search directory is <i>not</i> the one used by <b>ld</b>'s <b>-plugin</b> option. In order to make <b>nm</b> use the linker plugin it must be copied into the <i>${libdir}/bfd-plugins</i> directory. For GCC based compilations the linker plugin is called <i>liblto_plugin.so.0.0.0</i>. For Clang based compilations it is called <i>LLVMgold.so</i>. The GCC plugin is always backwards compatible with earlier versions, so it is sufficient to just copy the newest one.</p> </dd> 
<dt><b>--size-sort</b></dt> 
<dd>Sort symbols by size. For ELF objects symbol sizes are read from the ELF, for other object types the symbol sizes are computed as the difference between the value of the symbol and the value of the symbol with the next higher value. If the &quot;bsd&quot; output format is used the size of the symbol is printed, rather than the value, and <b>-S</b> must be used in order both size and value to be printed. <p>Note - this option does not work if <b>--undefined-only</b> has been enabled as undefined symbols have no size.</p> </dd> 
<dt><b>--special-syms</b></dt> 
<dd>Display symbols which have a target-specific special meaning. These symbols are usually used by the target for some special processing and are not normally helpful when included in the normal symbol lists. For example for ARM targets this option would skip the mapping symbols used to mark transitions between ARM code, THUMB code and data.</dd> 
<dt><b>--synthetic</b></dt> 
<dd>Include synthetic symbols in the output. These are special symbols created by the linker for various purposes. They are not shown by default since they are not part of the binary's original source code.</dd> 
<dt><b>--unicode=</b><i>[default|invalid|locale|escape|hex|highlight]</i></dt> 
<dd>Controls the display of UTF-8 encoded multibyte characters in strings. The default (<b>--unicode=default</b>) is to give them no special treatment. The <b>--unicode=locale</b> option displays the sequence in the current locale, which may or may not support them. The options <b>--unicode=hex</b> and <b>--unicode=invalid</b> display them as hex byte sequences enclosed by either angle brackets or curly braces. <p>The <b>--unicode=escape</b> option displays them as escape sequences (<i>\uxxxx</i>) and the <b>--unicode=highlight</b> option displays them as escape sequences highlighted in red (if supported by the output device). The colouring is intended to draw attention to the presence of unicode sequences where they might not be expected.</p> </dd> 
<dt><b>-W</b></dt> 
 
<dt><b>--no-weak</b></dt> 
<dd>Do not display weak symbols.</dd> 
<dt><b>--with-symbol-versions</b></dt> 
 
<dt><b>--without-symbol-versions</b></dt> 
<dd>Enables or disables the display of symbol version information. The version string is displayed as a suffix to the symbol name, preceded by an @ character. For example <b>foo@VER_1</b>. If the version is the default version to be used when resolving unversioned references to the symbol then it is displayed as a suffix preceded by two @ characters. For example <b>foo@@VER_2</b>. By default, symbol version information is displayed.</dd> 
<dt><b>--target=</b><i>bfdname</i></dt> 
<dd>Specify an object code format other than your system's default format.</dd> 
<dt><b>@</b><i>file</i></dt> 
<dd>Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. <p>Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ar/">ar</a></b>(1), <b><a href="/docs/linux/man/1-objdump/">objdump</a></b>(1), <b><a href="/docs/linux/man/1-ranlib/">ranlib</a></b>(1), and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
