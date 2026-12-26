---
title: "llvm-ifs(1)"
name: "llvm-ifs"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-ifs/"
description: "llvm-ifs – shared object stubbing tool"
---

<p>llvm-ifs – shared object stubbing tool</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-ifs [options] inputs</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-ifs</b> is a tool that jointly produces human-readable text-based stubs (.ifs files) for shared objects and linkable shared object stubs (.so files) from either ELF shared objects or text-based stubs. The text-based stubs is useful for monitoring ABI changes of the shared object. The linkable shared object stubs can be used to avoid unnecessary relinks when the ABI of shared libraries does not change.</p> <h2>IFS FORMATS</h2>
<p>Here is an example of the text representation (IFS) of a shared object produced by the <b>llvm-ifs</b>:</p> 
<pre>--- !ifs-v1
IFSVersion: 3.0
SoName: libtest.so /* Optional */
Target: x86_64-unknown-linux-gnu   /* Optional, format 1, same format as llvm target triple */
Target: { Arch: x86_64, Endianness: little, Bitwidth: 64 } /* Optional, format 2 */
NeededLibs:
  - libc.so.6
Symbols:
  - { Name: sym0, Type: Notype }
  - { Name: sym1, Type: Object, Size: 0 }
  - { Name: sym2, Type: Func, Weak: false }
  - { Name: sym3, Type: TLS }
  - { Name: sym4, Type: Unknown, Warning: foo }
...
</pre>
<ul> <li><b>IFSVersion</b>: Version of the IFS file for reader compatibility.</li> <li><b>SoName</b> (optional): Name of the shared object file that is being stubbed.</li> <li><b>Target</b> (optional): The architecture, endianness and bitwise information of this shared object. It can be either in explicit format or in implicit LLVM triple format. It can be optional and can be overridden from command line options.</li> <li><b>NeededLibs</b>: The list of the external shared objects that this library depends on.</li> <li><b>Symbols</b>: A collection of all data needed to link objects for each symbol, sorted by name in ascending order.</li>
</ul> <ul> <li><b>Name</b>: Symbol name.</li> <li><b>Type</b>: Whether the symbol is an object, function, no-type, thread local storage, or unknown. Symbol types not explicitly supported are mapped as unknown to improve signal-to-noise ratio.</li> <li><b>Size</b>: The size of the symbol in question, doesn’t apply to functions, and is optional for NoType symbols.</li> <li><b>Undefined</b>: Whether or not the symbol is defined in this shared object file.</li> <li><b>Weak</b>: Whether or not the symbol should be treated as weak.</li> <li><b>Warning</b> (optional): Warning text to output when this symbol is linked against.</li>
</ul>
<p>This YAML based text format contains everything that is needed to generate a linkable ELF shared object as well as an Apple TAPI format file. The ordering of symbols is sorted, so these files can be easily compared using diff tools. If the content of the file changes, it indicates a potentially ABI breaking change.</p> <h2>ELF STUB FORMAT</h2>
<p>A minimum ELF file that can be used by linker should have following sections properly populated:</p> <ul> <li>ELF header.</li> <li>Section headers.</li> <li>Dynamic symbol table (<b>.dynsym</b> section).</li> <li>Dynamic string table (<b>.dynstr</b> section).</li> <li>Dynamic table (<b>.dynamic</b> section).</li>
</ul> <ul> <li><b>DT_SYMTAB</b> entry.</li> <li><b>DT_STRTAB</b> entry.</li> <li><b>DT_STRSZ</b> entry.</li> <li><b>DT_NEEDED</b> entries. (optional)</li> <li><b>DT_SONAME</b> entry. (optional)</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Section header string table (<b>.shstrtab</b> section)</dd>
</dl><p>This ELF file may have compatibility issues with ELF analysis tools that rely on the program headers. Linkers like LLD work fine with such a minimum ELF file without errors.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--input-format=[IFS|ELF|OtherObjectFileFormats]</b></dt> 
<dd>Specify input file format. Currently, only text IFS files and ELF shared object files are supported. This flag is optional as the input format can be inferred.</dd>
</dl><dl> 
<dt><b>--output-elf=&lt;output-filename&gt;</b></dt> 
<dd>Specify the output file for ELF shared object stub.</dd>
</dl><dl> 
<dt><b>--output-ifs=&lt;output-filename&gt;</b></dt> 
<dd>Specify the output file for text IFS.</dd>
</dl><dl> 
<dt><b>--output-tbd=&lt;output-filename&gt;</b></dt> 
<dd>Specify the output file for Apple TAPI tbd.</dd>
</dl><dl> 
<dt><b>--arch=[x86_64|AArch64|...]</b></dt> 
<dd>This flag is optional and it should only be used when reading an IFS file which does not define the <b>Arch</b> (architecture). This flag defines the architecture of the output file, and can be any string supported by ELF ‘e_machine’ field. If the value is conflicting with the IFS file, an error will be reported and the program will stop.</dd>
</dl><dl> 
<dt><b>--endianness=[little|big]</b></dt> 
<dd>This flag is optional and it should only be used when reading an IFS file which does not define the <b>Endianness</b>. This flag defines the endianness of the output file. If the value is conflicting with the IFS file, an error will be reported and the program will stop.</dd>
</dl><dl> 
<dt><b>--bitwidth=[32|64]</b></dt> 
<dd>This flag is optional and it should only be used when reading an IFS file which does not define the <b>BitWidth</b>. This flag defines the bit width of the output file. If the value is conflicting with the input IFS file, an error will be reported and the program will stop.</dd>
</dl><dl> 
<dt><b>--target=&lt;target triple&gt;</b></dt> 
<dd>This flag is optional and should only be used when reading an IFS file which does not define any target information. This flag defines architecture, endianness and bit width of the output file using llvm target triple. This flag cannot be used simultaneously with other target related flags.</dd>
</dl><dl> 
<dt><b>--hint-ifs-target=&lt;target triple&gt;</b></dt> 
<dd>This flag is optional and should only be used when reading an ELF shared object and generating an IFS file. by default, llvm-ifs will use ‘<b>Arch</b>, <b>Endianness</b> and <b>BitWidth</b>’ fields to reflect the target information from the input object file. Using this flag will tell llvm-ifs the expected target triple in the output IFS file. If the value matches the target information from the object file, this value will be used in the ‘Target:’ filed in the generated IFS. If it conflicts with the input object file, an error will be reported and the program will stop.</dd>
</dl><dl> 
<dt><b>--hint-ifs-target</b></dt> 
<dd>This flag is optional and should only be used when outputting an IFS file. This flag strips the <b>Arch</b> field from the IFS file so it can be overridden later.</dd>
</dl><dl> 
<dt><b>--strip-ifs-endianness</b></dt> 
<dd>This flag is optional and should only be used when outputting an IFS file. This flag strips the <b>Endianness</b> field from the IFS file so it can be overridden later.</dd>
</dl><dl> 
<dt><b>--strip-ifs-bitwidth</b></dt> 
<dd>This flag is optional and should only be used when outputting an IFS file. This flag strips the <b>BitWidth</b> field from the IFS file so it can be overridden later.</dd>
</dl><dl> 
<dt><b>--strip-ifs-target</b></dt> 
<dd>This flag is optional and should only be used when outputting an IFS file. This flag strips the <b>Target</b> field from the IFS file so it can be overridden later.</dd>
</dl><dl> 
<dt><b>--write-if-changed</b></dt> 
<dd>When this flag is set, llvm-ifs will only write the output file if it does not already exist or the content will be different from the existing file.</dd>
</dl><dl> 
<dt><b>--strip-size</b></dt> 
<dd>When this flag is set, llvm-ifs will remove the size field from the output ifs file. This is useful for shared objects that only intend to be linked against position independent code which doesn’t need copy relocations, or where the size of an object is not a useful part of the abi to track.</dd>
</dl><h2>EXIT STATUS</h2>
<p>If <b>llvm-ifs</b> succeeds, it will exit with 0. Otherwise, if an error occurs, it will exit with a non-zero value.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
