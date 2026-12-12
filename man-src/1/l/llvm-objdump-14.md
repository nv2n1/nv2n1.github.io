---

title: "llvm-objdump-14(1)"
name: "llvm-objdump-14"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-objdump-14/"
description: "llvm-objdump – manual page for llvm-objdump 14"
---

<p> llvm-objdump &#8211; manual page for llvm-objdump 14 </p>
<h2>DESCRIPTION</h2>
<p> OVERVIEW: llvm object file dumper </p>
<p> USAGE: llvm-objdump [options] &lt;input object files&gt;</p>
<h3>OPTIONS:</h3>
<dl>
<dt><code>--adjust-vma</code>=<i>offset</i></dt>
<dd> Increase the displayed address by the specified offset</dd>
<dt><code>--all-headers</code></dt>
<dd> Display all available header information, relocation entries and the symbol table</dd>
<dt><code>--arch-name=</code>&lt;value&gt;</dt>
<dd> Target arch to disassemble for, see <code>--version</code> for available targets</dd>
<dt><code>--archive-headers</code></dt>
<dd> Display archive header information</dd>
<dt><code>-a</code></dt>
<dd> Alias for <code>--archive-headers</code></dd>
<dt><code>-C</code></dt>
<dd> Alias for <code>--demangle</code></dd>
<dt><code>--debug-vars-indent=</code>&lt;value&gt;</dt>
<dd> Distance to indent the source-level variable display, relative to the start of the disassembly</dd>
<dt><code>--debug-vars=</code>&lt;value&gt;</dt>
<dd> Print the locations (in registers or memory) of source-level variables alongside disassembly. Supported formats: ascii, unicode (default)</dd>
<dt><code>--demangle</code></dt>
<dd> Demangle symbol names</dd>
<dt><code>--disassemble-all</code></dt>
<dd> Disassemble all sections found in the input files</dd>
<dt><code>--disassemble-symbols=</code>&lt;value&gt;</dt>
<dd> List of symbols to disassemble. Accept demangled names when <code>--demangle</code> is specified, otherwise accept mangled names</dd>
<dt><code>--disassemble-zeroes</code></dt>
<dd> Do not skip blocks of zeroes when disassembling</dd>
<dt><code>--disassembler-options</code>=<i>options</i></dt>
<dd> Pass target specific disassembler options</dd>
<dt><code>--disassemble</code></dt>
<dd> Disassemble all executable sections found in the input files</dd>
<dt><code>--dwarf=</code>&lt;value&gt;</dt>
<dd> Dump the specified DWARF debug sections. The only supported value is &#8216;frames&#8217;</dd>
<dt><code>--dynamic-reloc</code></dt>
<dd> Display the dynamic relocation entries in the file</dd>
<dt><code>--dynamic-syms</code></dt>
<dd> Display the contents of the dynamic symbol table</dd>
<dt><code>-D</code></dt>
<dd> Alias for <code>--disassemble-all</code></dd>
<dt><code>-d</code></dt>
<dd> Alias for <code>--disassemble</code></dd>
<dt><code>--fault-map-section</code></dt>
<dd> Display the content of the fault map section</dd>
<dt><code>--file-headers</code></dt>
<dd> Display the contents of the overall file header</dd>
<dt><code>--full-contents</code></dt>
<dd> Display the content of each section</dd>
<dt><code>-f</code></dt>
<dd> Alias for <code>--file-headers</code></dd>
<dt><code>--headers</code></dt>
<dd> Alias for <code>--section-headers</code></dd>
<dt><code>--help</code></dt>
<dd> Display available options (<code>--help-hidden</code> for more)</dd>
<dt><code>-h</code></dt>
<dd> Alias for <code>--section-headers</code></dd>
<dt><code>-j</code> &lt;value&gt;</dt>
<dd> Alias for <code>--section</code></dd>
<dt><code>--line-numbers</code></dt>
<dd> When disassembling, display source line numbers. Implies <code>--disassemble</code></dd>
<dt><code>-l</code></dt>
<dd> Alias for <code>--line-numbers</code></dd>
<dt><code>--macho</code></dt>
<dd> Use MachO specific object file parser</dd>
<dt><code>--mattr</code>=<i>a1</i>,+a2,-a3,&#8230;</dt>
<dd> Target specific attributes (<code>--mattr</code>=<i>help</i> for details)</dd>
<dt><code>--mcpu</code>=<i>cpu-name</i></dt>
<dd> Target a specific cpu type (<code>--mcpu</code>=<i>help</i> for details)</dd>
<dt><code>-M</code> &lt;value&gt;</dt>
<dd> Alias for <code>--disassembler-options=</code></dd>
<dt><code>-m</code></dt>
<dd> Alias for <code>--macho</code></dd>
<dt><code>--no-leading-addr</code></dt>
<dd> When disassembling, do not print leading addresses</dd>
<dt><code>--no-print-imm-hex</code></dt>
<dd> Do not use hex format for immediate values (default)</dd>
<dt><code>--no-show-raw-insn</code></dt>
<dd> When disassembling instructions, do not print the instruction bytes.</dd>
<dt><code>--prefix-strip</code>=<i>prefix</i></dt>
<dd> Strip out initial directories from absolute paths. No effect without <code>--prefix</code></dd>
<dt><code>--prefix</code>=<i>prefix</i></dt>
<dd> Add prefix to absolute paths</dd>
<dt><code>--print-imm-hex</code></dt>
<dd> Use hex format for immediate values</dd>
<dt><code>--private-headers</code></dt>
<dd> Display format specific file headers</dd>
<dt><code>-p</code></dt>
<dd> Alias for <code>--private-headers</code></dd>
<dt><code>--raw-clang-ast</code></dt>
<dd> Dump the raw binary contents of the clang AST section</dd>
<dt><code>--reloc</code></dt>
<dd> Display the relocation entries in the file</dd>
<dt><code>-R</code></dt>
<dd> Alias for <code>--dynamic-reloc</code></dd>
<dt><code>-r</code></dt>
<dd> Alias for <code>--reloc</code></dd>
<dt><code>--section-headers</code></dt>
<dd> Display summaries of the headers for each section.</dd>
<dt><code>--section=</code>&lt;value&gt;</dt>
<dd> Operate on the specified sections only. With <code>--macho</code> dump segment,section</dd>
<dt><code>--show-lma</code></dt>
<dd> Display LMA column when dumping ELF section headers</dd>
<dt><code>--source</code></dt>
<dd> When disassembling, display source interleaved with the disassembly. Implies <code>--disassemble</code></dd>
<dt> <code>--start-address</code>=<i>address</i> Set the start address for disassembling, printing relocations and printing symbols</dt>
<dt><code>--stop-address</code>=<i>address</i></dt>
<dd>Set the stop address for disassembling, printing relocations and printing symbols</dd>
<dt><code>--symbol-description</code></dt>
<dd> Add symbol description for disassembly. This option is for XCOFF files only.</dd>
<dt><code>--symbolize-operands</code></dt>
<dd> Symbolize instruction operands when disassembling</dd>
<dt><code>--syms</code></dt>
<dd> Display the symbol table</dd>
<dt><code>-S</code></dt>
<dd> Alias for <code>--source</code></dd>
<dt><code>-s</code></dt>
<dd> Alias for <code>--full-contents</code></dd>
<dt><code>--triple=</code>&lt;value&gt;</dt>
<dd> Target triple to disassemble for, see <code>--version</code> for available targets</dd>
<dt><code>-T</code></dt>
<dd> Alias for <code>--dynamic-syms</code></dd>
<dt><code>-t</code></dt>
<dd> Alias for <code>--syms</code></dd>
<dt><code>--unwind-info</code></dt>
<dd> Display unwind information</dd>
<dt><code>-u</code></dt>
<dd> Alias for <code>--unwind-info</code></dd>
<dt><code>--version</code></dt>
<dd> Display the version of this program</dd>
<dt><code>-v</code></dt>
<dd> Alias for <code>--version</code></dd>
<dt><code>--wide</code></dt>
<dd> Ignored for compatibility with GNU objdump</dd>
<dt><code>--x86-asm-syntax</code>=<i>att</i></dt>
<dd> Emit AT&amp;T-style disassembly</dd>
<dt><code>--x86-asm-syntax</code>=<i>intel</i></dt>
<dd> Emit Intel-style disassembly</dd>
<dt><code>-x</code></dt>
<dd> Alias for <code>--all-headers</code></dd>
<dt><code>-z</code></dt>
<dd> Alias for <code>--disassemble-zeroes</code></dd></dl>
<h3>llvm-objdump MachO Specific Options:</h3>
<dl>
<dt><code>--arch=</code>&lt;value&gt;</dt>
<dd> architecture(s) from a Mach-O file to dump</dd>
<dt><code>--archive-member-offsets</code></dt>
<dd> Print the offset to each archive member for Mach-O archives (requires <code>--macho</code> and <code>--archive-headers</code>)</dd>
<dt><code>--bind</code></dt>
<dd> Display mach-o binding info</dd>
<dt><code>--data-in-code</code></dt>
<dd> Print the data in code table for Mach-O objects (requires <code>--macho</code>)</dd>
<dt><code>--dis-symname</code> &lt;value&gt;</dt>
<dd> disassemble just this symbol&#8217;s instructions (requires <code>--macho</code>)</dd>
<dt><code>--dsym=</code>&lt;value&gt;</dt>
<dd> Use .dSYM file for debug info</dd>
<dt><code>--dylib-id</code></dt>
<dd> Print the shared library&#8217;s id for the dylib Mach-O file (requires <code>--macho</code>)</dd>
<dt><code>--dylibs-used</code></dt>
<dd> Print the shared libraries used for linked Mach-O files (requires <code>--macho</code>)</dd>
<dt><code>--exports-trie</code></dt>
<dd> Display mach-o exported symbols</dd>
<dt><code>--full-leading-addr</code></dt>
<dd> Print full leading address</dd>
<dt><code>--function-starts</code></dt>
<dd> Print the function starts table for Mach-O objects (requires <code>--macho</code>)</dd>
<dt><code>-g</code></dt>
<dd> Print line information from debug info if available</dd>
<dt><code>--indirect-symbols</code></dt>
<dd> Print indirect symbol table for Mach-O objects (requires <code>--macho</code>)</dd>
<dt><code>--info-plist</code></dt>
<dd> Print the info plist section as strings for Mach-O objects (requires <code>--macho</code>)</dd>
<dt><code>--lazy-bind</code></dt>
<dd> Display mach-o lazy binding info</dd>
<dt><code>--link-opt-hints</code></dt>
<dd> Print the linker optimization hints for Mach-O objects (requires <code>--macho</code>)</dd>
<dt><code>--no-leading-headers</code></dt>
<dd> Print no leading headers</dd>
<dt> <code>--no-symbolic-operands</code> do not symbolic operands when disassembling (requires <code>--macho</code>)</dt>
<dt><code>--non-verbose</code></dt>
<dd>Print the info for Mach-O objects in non-verbose or numeric form (requires <code>--macho</code>)</dd>
<dt><code>--objc-meta-data</code></dt>
<dd> Print the Objective-C runtime meta data for Mach-O files (requires <code>--macho</code>)</dd>
<dt><code>--private-header</code></dt>
<dd> Display only the first format specific file header</dd>
<dt><code>--rebase</code></dt>
<dd> Display mach-o rebasing info</dd>
<dt><code>--rpaths</code></dt>
<dd> Print the runtime search paths for the Mach-O file (requires <code>--macho</code>)</dd>
<dt><code>--universal-headers</code></dt>
<dd> Print Mach-O universal headers (requires <code>--macho</code>)</dd>
<dt><code>--weak-bind</code></dt>
<dd> Display mach-o weak binding info</dd></dl>
<p> Pass @FILE as argument to read options from FILE. </p>
