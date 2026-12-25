---

title: "llvm-nm(1)"
name: "llvm-nm"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-nm/"
description: "llvm-nm – list LLVM bitcode and object file's symbol table"
---

<p>llvm-nm – list LLVM bitcode and object file's symbol table</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-nm [options] [filenames…]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llvm-nm</b> utility lists the names of symbols from LLVM bitcode files, object files, and archives. Each symbol is listed along with some simple information about its provenance. If no filename is specified, <i>a.out</i> is used as the input. If <i>-</i> is used as a filename, <b>llvm-nm</b> will read a file from its standard input stream.</p>
<p><b>llvm-nm</b>’s default output format is the traditional BSD <b>nm</b> output format. Each such output record consists of an (optional) 8-digit hexadecimal address, followed by a type code character, followed by a name, for each symbol. One record is printed per line; fields are separated by spaces. When the address is omitted, it is replaced by 8 spaces.</p>
<p>The supported type code characters are as follows. Where both lower and upper-case characters are listed for the same meaning, a lower-case character represents a local symbol, whilst an upper-case character represents a global (external) symbol:</p>
<p>a, A</p> <p>Absolute symbol.</p><p>b, B</p> <p>Uninitialized data (bss) object.</p><p>C</p> <p>Common symbol. Multiple definitions link together into one definition.</p><p>d, D</p> <p>Writable data object.</p><p>i, I</p> <p>COFF: .idata symbol or symbol in a section with IMAGE_SCN_LNK_INFO set.</p><p>n</p> <p>ELF: local symbol from non-alloc section.</p><p>COFF: debug symbol.</p>
<p>N</p> <p>ELF: debug section symbol, or global symbol from non-alloc section.</p><p>s, S</p> <p>COFF: section symbol.</p><p>Mach-O: absolute symbol or symbol from a section other than __TEXT_EXEC __text, __TEXT __text, __DATA __data, or __DATA __bss.</p>
<p>r, R</p> <p>Read-only data object.</p><p>t, T</p> <p>Code (text) object.</p><p>u</p> <p>ELF: GNU unique symbol.</p><p>U</p> <p>Named object is undefined in this file.</p><p>v</p> <p>ELF: Undefined weak object. It is not a link failure if the object is not defined.</p><p>V</p> <p>ELF: Defined weak object symbol. This definition will only be used if no regular definitions exist in a link. If multiple weak definitions and no regular definitions exist, one of the weak definitions will be used.</p><p>w</p> <p>Undefined weak symbol other than an ELF object symbol. It is not a link failure if the symbol is not defined.</p><p>W</p> <p>Defined weak symbol other than an ELF object symbol. This definition will only be used if no regular definitions exist in a link. If multiple weak definitions and no regular definitions exist, one of the weak definitions will be used.</p><p>-</p> <p>Mach-O: N_STAB symbol.</p><p>?</p> <p>Something unrecognizable.</p><p>Because LLVM bitcode files typically contain objects that are not considered to have addresses until they are linked into an executable image or dynamically compiled “just-in-time”, <b>llvm-nm</b> does not print an address for any symbol in an LLVM bitcode file, even symbols which are defined in the bitcode file.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-B</b></dt> 
<dd>Use BSD output format. Alias for <b>--format=bsd</b>.</dd>
</dl><dl> 
<dt><b>-X</b></dt> 
<dd>Specify the type of XCOFF object file, ELF object file, or IR object file input from command line or from archive files that llvm-nm should examine. The mode must be one of the following:</dd>
</dl> <dl> 
<dt><b>32</b></dt> 
<dd>Process only 32-bit object files.</dd> 
<dt><b>64</b></dt> 
<dd>Process only 64-bit object files.</dd> 
<dt><b>32_64</b></dt> 
<dd>Process both 32-bit and 64-bit object files.</dd> 
<dt><b>any</b></dt> 
<dd>Process all the supported object files.</dd>
</dl>
<p>On AIX OS, the default is to process 32-bit object files only and to ignore 64-bit objects. The can be changed by setting the OBJECT_MODE environment variable. For example, OBJECT_MODE=64 causes <b>llvm-nm</b> to process 64-bit objects and ignore 32-bit objects. The -X flag overrides the OBJECT_MODE variable.</p>
<p>On other operating systems, the default is to process all object files: the OBJECT_MODE environment variable is not supported.</p>
<dl> 
<dt><b>--debug-syms, -a</b></dt> 
<dd>Show all symbols, even those usually suppressed.</dd>
</dl><dl> 
<dt><b>--defined-only, -U</b></dt> 
<dd>Print only symbols defined in this file.</dd>
</dl><dl> 
<dt><b>--demangle, -C</b></dt> 
<dd>Demangle symbol names.</dd>
</dl><dl> 
<dt><b>--dynamic, -D</b></dt> 
<dd>Display dynamic symbols instead of normal symbols.</dd>
</dl><dl> 
<dt><b>--export-symbols</b></dt> 
<dd>Print sorted symbols with their visibility (if applicable), with duplicates removed.</dd>
</dl><dl> 
<dt><b>--extern-only, -g</b></dt> 
<dd>Print only symbols whose definitions are external; that is, accessible from other files.</dd>
</dl><dl> 
<dt><b>--format=&lt;format&gt;, -f</b></dt> 
<dd>Select an output format; <i>format</i> may be <i>sysv</i>, <i>posix</i>, <i>darwin</i>, <i>bsd</i> or <i>just-symbols</i>. The default is <i>bsd</i>.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>Print a summary of command-line options and their meanings.</dd>
</dl><dl> 
<dt><b>-j</b></dt> 
<dd>Print just the symbol names. Alias for <i>–format=just-symbols`</i>.</dd>
</dl><dl> 
<dt><b>--line-numbers, -l</b></dt> 
<dd>Use debugging information to print the filenames and line numbers where symbols are defined. Undefined symbols have the location of their first relocation printed instead.</dd>
</dl><dl> 
<dt><b>-m</b></dt> 
<dd>Use Darwin format. Alias for <b>--format=darwin</b>.</dd>
</dl><dl> 
<dt><b>--no-demangle</b></dt> 
<dd>Don’t demangle symbol names. This is the default.</dd>
</dl><dl> 
<dt><b>--no-llvm-bc</b></dt> 
<dd>Disable the LLVM bitcode reader.</dd>
</dl><dl> 
<dt><b>--no-sort, -p</b></dt> 
<dd>Show symbols in the order encountered.</dd>
</dl><dl> 
<dt><b>--no-weak, -W</b></dt> 
<dd>Don’t print weak symbols.</dd>
</dl><dl> 
<dt><b>--numeric-sort, -n, -v</b></dt> 
<dd>Sort symbols by address.</dd>
</dl><dl> 
<dt><b>--portability, -P</b></dt> 
<dd>Use POSIX.2 output format. Alias for <b>--format=posix</b>.</dd>
</dl><dl> 
<dt><b>--print-armap</b></dt> 
<dd>Print the archive symbol table, in addition to the symbols.</dd>
</dl><dl> 
<dt><b>--print-file-name, -A, -o</b></dt> 
<dd>Precede each symbol with the file it came from.</dd>
</dl><dl> 
<dt><b>--print-size, -S</b></dt> 
<dd>Show symbol size as well as address (not applicable for Mach-O).</dd>
</dl><dl> 
<dt><b>--quiet</b></dt> 
<dd>Suppress ‘no symbols’ diagnostic.</dd>
</dl><dl> 
<dt><b>--radix=&lt;RADIX&gt;, -t</b></dt> 
<dd>Specify the radix of the symbol address(es). Values accepted are <i>d</i> (decimal), <i>x</i> (hexadecimal) and <i>o</i> (octal).</dd>
</dl><dl> 
<dt><b>--reverse-sort, -r</b></dt> 
<dd>Sort symbols in reverse order.</dd>
</dl><dl> 
<dt><b>--size-sort</b></dt> 
<dd>Sort symbols by size.</dd>
</dl><dl> 
<dt><b>--special-syms</b></dt> 
<dd>Do not filter special symbols from the output.</dd>
</dl><dl> 
<dt><b>--undefined-only, -u</b></dt> 
<dd>Print only undefined symbols.</dd>
</dl><dl> 
<dt><b>--version, -V</b></dt> 
<dd>Display the version of the <b>llvm-nm</b> executable, then exit. Does not stack with other commands.</dd>
</dl><dl> 
<dt><b>@&lt;FILE&gt;</b></dt> 
<dd>Read command-line options from response file <i>&lt;FILE&gt;</i>.</dd>
</dl><h2>MACH-O SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--add-dyldinfo</b></dt> 
<dd>Add symbols from the dyldinfo, if they are not already in the symbol table. This is the default.</dd>
</dl><dl> 
<dt><b>--add-inlinedinfo</b></dt> 
<dd>Add symbols from the inlined libraries, TBD file inputs only.</dd>
</dl><dl> 
<dt><b>--arch=&lt;arch1[,arch2,...]&gt;</b></dt> 
<dd>Dump the symbols from the specified architecture(s).</dd>
</dl><dl> 
<dt><b>--dyldinfo-only</b></dt> 
<dd>Dump only symbols from the dyldinfo.</dd>
</dl><dl> 
<dt><b>--no-dyldinfo</b></dt> 
<dd>Do not add any symbols from the dyldinfo.</dd>
</dl><dl> 
<dt><b>-s &lt;segment&gt; &lt;section&gt;</b></dt> 
<dd>Dump only symbols from this segment and section name.</dd>
</dl><dl> 
<dt><b>-x</b></dt> 
<dd>Print symbol entry in hex.</dd>
</dl><h2>XCOFF SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--no-rsrc</b></dt> 
<dd>Exclude resource file symbols (<b>__rsrc</b>) from export symbol list.</dd>
</dl><h2>BUGS</h2> <dl> 
<dt>•</dt> 
<dd><b>llvm-nm</b> does not support the full set of arguments that GNU <b>nm</b> does.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><b>llvm-nm</b> exits with an exit code of zero.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-llvm-ar/">llvm-ar</a>(1) &lt;llvm-ar.html&gt;</b>, <b>llvm-objdump(1) &lt;llvm-objdump.html&gt;</b>, <b>llvm-readelf(1) &lt;llvm-readelf.html&gt;</b>, <b>llvm-readobj(1) &lt;llvm-readobj.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
