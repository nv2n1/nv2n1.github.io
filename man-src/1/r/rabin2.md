---
title: "rabin2(1)"
name: "rabin2"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rabin2/"
description: "rabin2 – Binary Information Extractor"
---

<p><code>rabin2</code> – Binary Information Extractor</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rabin2</code></td> <td>[<code>-AcdeEghHiIjJlLMpqQrRsStuUVvwxZ</code>] [<code>-a</code> <var>arch</var>] [<code>-b</code> <var>bits</var>] [<code>-B</code> <var>addr</var>] [<code>-C</code> <var>fmt:C:[D]</var>] [<code>-D</code> <var>lang sym|-</var>] [<code>-f</code> <var>subbin</var>] [<code>-F</code> <var>binfmt</var>] [<code>-k</code> <var>query</var>] [<code>-K</code> <var>algo</var>] [<code>-m</code> <var>addr</var>] [<code>-n</code> <var>str</var>] [<code>-N</code> <var>minlen:maxlen</var>] [<code>-o</code> <var>str</var>] [<code>-O</code> <var>binop</var>] [<code>-X</code> <var>fmt file ...</var>] [<code>-@</code> <var>addr</var>] <var>file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>A binary information extractor supporting ELF, PE, MZ, and Mach-O formats, providing details on headers, sections, symbols, imports, exports, and debug data.</p>
<p>Most options are also available within the radare2 'i' command (type 'i?' for help).</p>
<dl> 
<dt><code>-@</code> <var>addr</var></dt> 
<dd>Show section, symbol or import at given address</dd> 
<dt><code>-A</code></dt> 
<dd>List sub-binaries and their associated arch-bits pairs</dd> 
<dt><code>-a</code> <var>arch</var></dt> 
<dd>Set arch (x86, arm, .. or &lt;arch&gt;_&lt;bits&gt;)</dd> 
<dt><code>-b</code> <var>bits</var></dt> 
<dd>Set bits (32, 64, ...)</dd> 
<dt><code>-B</code> <var>addr</var></dt> 
<dd>Override base address (for address independent binaries)</dd> 
<dt><code>-c</code></dt> 
<dd>List classes</dd> 
<dt><code>-cc</code></dt> 
<dd>List classes in header format</dd> 
<dt><code>-C</code> <var>[fmt:C[:D]]</var></dt> 
<dd>Create [elf,mach0,pe] with Code and Data hexpairs (see -a)</dd> 
<dt><code>-d</code></dt> 
<dd>Show debug/dwarf information</dd> 
<dt><code>-D</code> <var>lang symbolname|-</var></dt> 
<dd>Demangle symbol name (or - to read from stdin) for lang (cxx, ibmxl, swift, java, msvc, ..)</dd> 
<dt><code>-e</code></dt> 
<dd>Program entrypoint</dd> 
<dt><code>-ee</code></dt> 
<dd>Constructor/destructor entrypoints</dd> 
<dt><code>-E</code></dt> 
<dd>Globally exportable symbols</dd> 
<dt><code>-f</code> <var>subbin</var></dt> 
<dd>Select sub-binary architecture. Useful for fat-mach0 binaries</dd> 
<dt><code>-F</code> <var>binfmt</var></dt> 
<dd>Force to use that bin plugin (ignore header check)</dd> 
<dt><code>-g</code></dt> 
<dd>Same as -SMZIHVResizcld -SS -SSS -ee (show all info)</dd> 
<dt><code>-G</code> <var>addr</var></dt> 
<dd>Load address . address to header</dd> 
<dt><code>-h</code></dt> 
<dd>Show this help message</dd> 
<dt><code>-H</code></dt> 
<dd>Header fields</dd> 
<dt><code>-I</code></dt> 
<dd>Binary info</dd> 
<dt><code>-i</code></dt> 
<dd>Imports (symbols imported from libraries)</dd> 
<dt><code>-j</code></dt> 
<dd>Output in json</dd> 
<dt><code>-J</code> <var>var</var></dt> 
<dd>Display environment variable</dd> 
<dt><code>-k</code> <var>query</var></dt> 
<dd>Perform SDB query on loaded file. For example: '*'</dd> 
<dt><code>-K</code> <var>algo</var></dt> 
<dd>Calculate section checksums (md5, sha1, ..)</dd> 
<dt><code>-l</code></dt> 
<dd>List linked libraries to the binary</dd> 
<dt><code>-L</code> <var>plugin</var></dt> 
<dd>List supported bin plugins or plugin details</dd> 
<dt><code>-m</code> <var>addr</var></dt> 
<dd>Show source line at addr</dd> 
<dt><code>-M</code></dt> 
<dd>Main (show address of main symbol)</dd> 
<dt><code>-n</code> <var>str</var></dt> 
<dd>Show section, symbol or import named str</dd> 
<dt><code>-N</code> <var>minlen:maxlen</var></dt> 
<dd>Force min:max number of chars per string (see -z and -zz)</dd> 
<dt><code>-o</code> <var>str</var></dt> 
<dd>Output file/folder for write operations (out by default)</dd> 
<dt><code>-O</code> <var>binop</var></dt> 
<dd>Perform binary operation on target binary (dump, resize, change sections, ...). Use -O help for more information: <pre> e/0x8048000       change entrypoint
 d/s/1024          dump symbols
 d/S/.text         dump section
 r/.data/1024      resize section
 R                 remove RPATH
 a/l/libfoo.dylib  add library
 p/.data/rwx       change section permissions
 c                 show Codesign data
 C                 show LDID entitlements</pre> </dd> 
<dt><code>-p</code></dt> 
<dd>Show always physical addresses</dd> 
<dt><code>-P</code></dt> 
<dd>Show debug/pdb information</dd> 
<dt><code>-PP</code></dt> 
<dd>Download pdb file for binary</dd> 
<dt><code>-q</code></dt> 
<dd>Be quiet, just show less data</dd> 
<dt><code>-qq</code></dt> 
<dd>Show less info (no addr/size for -z for ex.)</dd> 
<dt><code>-Q</code></dt> 
<dd>Show load address used by dlopen (non-aslr libs)</dd> 
<dt><code>-r</code></dt> 
<dd>Radare output</dd> 
<dt><code>-R</code></dt> 
<dd>Relocations</dd> 
<dt><code>-s</code></dt> 
<dd>Symbols</dd> 
<dt><code>-S</code></dt> 
<dd>Sections</dd> 
<dt><code>-SS</code></dt> 
<dd>Segments</dd> 
<dt><code>-SSS</code></dt> 
<dd>Sections mapping to segments</dd> 
<dt><code>-t</code></dt> 
<dd>Display file hashes</dd> 
<dt><code>-T</code></dt> 
<dd>Display file signature, certificates and signing details</dd> 
<dt><code>-u</code></dt> 
<dd>Unfiltered (no rename duplicated symbols/sections)</dd> 
<dt><code>-U</code></dt> 
<dd>Resources</dd> 
<dt><code>-v</code></dt> 
<dd>Display version and quit</dd> 
<dt><code>-V</code></dt> 
<dd>Show binary version information</dd> 
<dt><code>-w</code></dt> 
<dd>Display try/catch blocks</dd> 
<dt><code>-x</code></dt> 
<dd>Extract sub-binaries contained in file (for example inside FAT mach-o binaries)</dd> 
<dt><code>-X</code> <var>format file ...</var></dt> 
<dd>Package in fat or zip the given files</dd> 
<dt><code>-z</code></dt> 
<dd>Strings (from data section)</dd> 
<dt><code>-Z</code></dt> 
<dd>Guess size of binary program</dd> 
<dt><code>-zz</code></dt> 
<dd>Show strings from raw bins</dd> 
<dt><code>-zzz</code></dt> 
<dd>Dump raw strings to stdout (for huge files)</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>R2_NOPLUGINS</code></dt> 
<dd>Same as r2 -N. Do not load shared plugins</dd> 
<dt><code>R2_PLUGINS_ORDER</code></dt> 
<dd>Plugin load order: i=internal, e=env, h=home, s=system; default=iehs; ? prints help</dd> 
<dt><code>RABIN2_ARGS</code></dt> 
<dd>Ignore CLI and use these arguments instead</dd> 
<dt><code>RABIN2_CHARSET</code></dt> 
<dd>Set default value charset for -z strings</dd> 
<dt><code>RABIN2_DEBASE64</code></dt> 
<dd>Same as r2 -e bin.str.debase64 - try to decode all strings as base64 if possible</dd> 
<dt><code>RABIN2_DEMANGLE</code></dt> 
<dd>Same as r2 -e bin.demangle - demangle symbols</dd> 
<dt><code>RABIN2_DEMANGLE_CMD</code></dt> 
<dd>Same as r2 -e bin.demangle.cmd - try to purge false positives</dd> 
<dt><code>RABIN2_DEMANGLE_TRYLIB</code></dt> 
<dd>Same as r2 -e bin.demangle.trylib=&lt;bool&gt; - load Swift libs to demangle (default: false)</dd> 
<dt><code>RABIN2_LANG</code></dt> 
<dd>Same as r2 -e bin.lang - assume lang for demangling</dd> 
<dt><code>RABIN2_MACHO_NOFUNCSTARTS</code></dt> 
<dd>If set it will ignore the FUNCSTART information</dd> 
<dt><code>RABIN2_MACHO_NOSWIFT</code></dt> 
<dd>Avoid parsing the swift metadata</dd> 
<dt><code>RABIN2_MACHO_SKIPFIXUPS</code></dt> 
<dd>Do not parse the mach-o chained fixups</dd> 
<dt><code>RABIN2_MAXSTRBUF</code></dt> 
<dd>Same as r2 -e bin.str.maxbuf - specify maximum buffer size</dd> 
<dt><code>RABIN2_PDBSERVER</code></dt> 
<dd>Same as r2 -e pdb.server - use alternative PDB server</dd> 
<dt><code>RABIN2_PREFIX</code></dt> 
<dd>Same as r2 -e bin.prefix - prefix symbols/sections/relocs with a specific string</dd> 
<dt><code>RABIN2_STRFILTER</code></dt> 
<dd>Same as r2 -e bin.str.filter</dd> 
<dt><code>RABIN2_STRPURGE</code></dt> 
<dd>Same as r2 -e bin.str.purge - try to purge false positives</dd> 
<dt><code>RABIN2_SYMSTORE</code></dt> 
<dd>Same as r2 -e pdb.symstore - path to downstream symbol store</dd> 
<dt><code>RABIN2_VERBOSE</code></dt> 
<dd>Same as r2 -e bin.verbose=true - show debugging messages from the parser</dd>
</dl> <h2>EXAMPLES</h2>
<p>List symbols of a program</p>
<p> <br/> $ rabin2 -s a.out</p>
<p>Get offset of symbol</p>
<p> <br/> $ rabin2 -n _main a.out</p>
<p>Get entrypoint</p>
<p> <br/> $ rabin2 -e a.out</p>
<p>Load symbols and imports from radare2</p>
<p> <br/> $ r2 -n /bin/ls <br/> [0x00000000]&gt; .!rabin2 -prsi $FILE</p> <h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>AUTHORS</h2>
<p>Written by pancake &lt;pancake@nopcode.org&gt;.</p>
