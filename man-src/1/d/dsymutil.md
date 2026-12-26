---
title: "dsymutil(1)"
name: "dsymutil"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dsymutil/"
description: "dsymutil – manipulate archived DWARF debug symbol files"
---

<p>dsymutil – manipulate archived DWARF debug symbol files</p> <h2>SYNOPSIS</h2>
<pre><code>dsymutil [options] executable</code></pre><h2>DESCRIPTION</h2>
<p><b>dsymutil</b> links the DWARF debug information found in the object files for an executable <i>executable</i> by using debug symbols information contained in its symbol table. By default, the linked debug information is placed in a <b>.dSYM</b> bundle with the same name as the executable.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--accelerator=&lt;accelerator type&gt;</b></dt> 
<dd>Specify the desired type of accelerator table. Valid options are ‘Apple’, ‘Dwarf’, ‘Default’ and ‘None’.</dd>
</dl><dl> 
<dt><b>--arch &lt;arch&gt;</b></dt> 
<dd>Link DWARF debug information only for specified CPU architecture types. Architectures may be specified by name. When using this option, an error will be returned if any architectures can not be properly linked. This option can be specified multiple times, once for each desired architecture. All CPU architectures will be linked by default and any architectures that can’t be properly linked will cause <b>dsymutil</b> to return an error.</dd>
</dl><dl> 
<dt><b>--build-variant-suffix &lt;suffix=buildvariant&gt;</b></dt> 
<dd>Specify the build variant suffix used to build the executable file. There can be multiple variants for the binary of a product, each built slightly differently. The most common build variants are ‘debug’ and ‘profile’. Setting the DYLD_IMAGE_SUFFIX environment variable will cause dyld to load the specified variant at runtime.</dd>
</dl><dl> 
<dt><b>--dump-debug-map</b></dt> 
<dd>Dump the <i>executable</i>’s debug-map (the list of the object files containing the debug information) in YAML format and exit. No DWARF link will take place.</dd>
</dl> <dl> 
<dt><b>-D &lt;path&gt;</b></dt> 

</dl>
<p>Specify a directory that contain dSYM files to search for. This is used for mergeable libraries, so dsymutil knows where to look for dSYM files with debug information about symbols present in those libraries.</p><dl> 
<dt><b>--fat64</b></dt> 
<dd>Use a 64-bit header when emitting universal binaries.</dd>
</dl><dl> 
<dt><b>--flat, -f</b></dt> 
<dd>Produce a flat dSYM file. A <b>.dwarf</b> extension will be appended to the executable name unless the output file is specified using the <b>-o</b> option.</dd>
</dl><dl> 
<dt><b>--gen-reproducer</b></dt> 
<dd>Generate a reproducer consisting of the input object files. Alias for –reproducer=GenerateOnExit.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>Print this help output.</dd>
</dl><dl> 
<dt><b>--include-swiftmodules-from-interface</b></dt> 
<dd>Whether or not to copy binary swiftmodules built from textual .swiftinterface files into the dSYM bundle. These typically come only from the SDK (since textual interfaces require library evolution) and thus are a waste of space to copy into the bundle. Turn this on if the swiftmodules are different from those in the SDK.</dd>
</dl><dl> 
<dt><b>--keep-function-for-static</b></dt> 
<dd>Make a static variable keep the enclosing function even if it would have been omitted otherwise.</dd>
</dl><dl> 
<dt><b>--no-object-timestamp</b></dt> 
<dd>Don’t check timestamp for object files.</dd>
</dl><dl> 
<dt><b>--no-odr</b></dt> 
<dd>Do not use ODR (One Definition Rule) for uniquing C++ types.</dd>
</dl><dl> 
<dt><b>--no-output</b></dt> 
<dd>Do the link in memory, but do not emit the result file.</dd>
</dl><dl> 
<dt><b>--no-swiftmodule-timestamp</b></dt> 
<dd>Don’t check the timestamp for swiftmodule files.</dd>
</dl><dl> 
<dt><b>--num-threads &lt;threads&gt;, -j &lt;threads&gt;</b></dt> 
<dd>Specifies the maximum number (<b>n</b>) of simultaneous threads to use when linking multiple architectures.</dd>
</dl><dl> 
<dt><b>--object-prefix-map &lt;prefix=remapped&gt;</b></dt> 
<dd>Remap object file paths (but no source paths) before processing. Use this for Clang objects where the module cache location was remapped using <b>-fdebug-prefix-map</b>; to help dsymutil find the Clang module cache.</dd>
</dl><dl> 
<dt><b>--oso-prepend-path &lt;path&gt;</b></dt> 
<dd>Specifies a <b>path</b> to prepend to all debug symbol object file paths.</dd>
</dl><dl> 
<dt><b>--out &lt;filename&gt;, -o &lt;filename&gt;</b></dt> 
<dd>Specifies an alternate <b>path</b> to place the dSYM bundle. The default dSYM bundle path is created by appending <b>.dSYM</b> to the executable name.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Enable quiet mode and limit output.</dd>
</dl><dl> 
<dt><b>--remarks-drop-without-debug</b></dt> 
<dd>Drop remarks without valid debug locations. Without this flags, all remarks are kept.</dd>
</dl><dl> 
<dt><b>--remarks-output-format &lt;format&gt;</b></dt> 
<dd>Specify the format to be used when serializing the linked remarks.</dd>
</dl><dl> 
<dt><b>--remarks-prepend-path &lt;path&gt;</b></dt> 
<dd>Specify a directory to prepend the paths of the external remark files.</dd>
</dl><dl> 
<dt><b>--reproducer &lt;mode&gt;</b></dt> 
<dd>Specify the reproducer generation mode. Valid options are ‘GenerateOnExit’, ‘GenerateOnCrash’, ‘Use’, ‘Off’.</dd>
</dl><dl> 
<dt><b>--statistics</b></dt> 
<dd>Print statistics about the contribution of each object file to the linked debug info. This prints a table after linking with the object file name, the size of the debug info in the object file (in bytes) and the size contributed (in bytes) to the linked dSYM. The table is sorted by the output size listing the object files with the largest contribution first.</dd>
</dl><dl> 
<dt><b>-s, --symtab</b></dt> 
<dd>Dumps the symbol table found in <i>executable</i> or object file(s) and exits.</dd>
</dl><dl> 
<dt><b>-S</b></dt> 
<dd>Output textual assembly instead of a binary dSYM companion file.</dd>
</dl><dl> 
<dt><b>--toolchain &lt;toolchain&gt;</b></dt> 
<dd>Embed the toolchain in the dSYM bundle’s property list.</dd>
</dl><dl> 
<dt><b>-u, --update</b></dt> 
<dd>Update an existing dSYM file to contain the latest accelerator tables and other DWARF optimizations. This option will rebuild the ‘.apple_names’ and ‘.apple_types’ hashed accelerator tables.</dd>
</dl><dl> 
<dt><b>--use-reproducer &lt;path&gt;</b></dt> 
<dd>Use the object files from the given reproducer path. Alias for –reproducer=Use.</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Display verbose information when linking.</dd>
</dl><dl> 
<dt><b>--verify</b></dt> 
<dd>Run the DWARF verifier on the linked DWARF debug info.</dd>
</dl><dl> 
<dt><b>-v, --version</b></dt> 
<dd>Display the version of the tool.</dd>
</dl><dl> 
<dt><b>-y</b></dt> 
<dd>Treat <i>executable</i> as a YAML debug-map rather than an executable.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>dsymutil</b> returns 0 if the DWARF debug information was linked successfully. Otherwise, it returns 1.</p> <h2>SEE ALSO</h2>
<p><b>llvm-dwarfdump(1) &lt;llvm-dwarfdump.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
