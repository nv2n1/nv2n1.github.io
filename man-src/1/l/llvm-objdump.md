---
title: "llvm-objdump(1)"
name: "llvm-objdump"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-objdump/"
description: "llvm-objdump – manual page for llvm-objdump 22"
---

<p>llvm-objdump – manual page for llvm-objdump 22</p> <h2>DESCRIPTION</h2>
<p>OVERVIEW: llvm object file dumper</p>
<p>USAGE: llvm-objdump [options] &lt;input object files&gt;</p> <h3>OPTIONS:</h3>
<dl> 
<dt><b>--adjust-vma</b>=<i>offset</i></dt> 
<dd>Increase the displayed address by the specified offset</dd> 
<dt><b>--all-headers</b></dt> 
<dd>Display all available header information, relocation entries and the symbol table</dd> 
<dt><b>--arch-name=</b>&lt;value&gt;</dt> 
<dd>Target arch to disassemble for, see <b>--version</b> for available targets</dd> 
<dt><b>--archive-headers</b></dt> 
<dd>Display archive header information</dd> 
<dt><b>-a</b></dt> 
<dd>Alias for <b>--archive-headers</b></dd> 
<dt><b>--build-id=</b>&lt;hex&gt;</dt> 
<dd>Build ID to look up. Once found, added as an input file</dd> 
<dt><b>-C</b></dt> 
<dd>Alias for <b>--demangle</b></dd> 
<dt><b>--debug-file-directory=</b>&lt;dir&gt;</dt> 
<dd>Path to directory where to look for debug files</dd> 
<dt><b>--debug-indent=</b>&lt;value&gt;</dt> 
<dd>Distance to indent the source-level variable and inlined function display, relative to the start of the disassembly</dd> 
<dt><b>--debug-inlined-funcs=</b>&lt;value&gt;</dt> 
<dd>Print the locations of inlined functions alongside disassembly. Supported formats: ascii, limits-only, and unicode (default)</dd> 
<dt><b>--debug-vars=</b>&lt;value&gt;</dt> 
<dd>Print the locations (in registers or memory) of source-level variables alongside disassembly. Supported formats: ascii, unicode (default)</dd> 
<dt><b>--debuginfod</b></dt> 
<dd>Use debuginfod to find debug files</dd> 
<dt><b>--demangle</b></dt> 
<dd>Demangle symbol names</dd> 
<dt><b>--disassemble-all</b></dt> 
<dd>Disassemble all sections found in the input files</dd> 
<dt><b>--disassemble-symbols=</b>&lt;value&gt;</dt> 
<dd>List of symbols to disassemble. Accept demangled names when <b>--demangle</b> is specified, otherwise accept mangled names</dd> 
<dt><b>--disassemble-zeroes</b></dt> 
<dd>Do not skip blocks of zeroes when disassembling</dd> 
<dt><b>--disassembler-color</b>=<i>mode</i></dt> 
<dd>Enable or disable disassembler color output. Valid options are &quot;on&quot;, &quot;off&quot; and &quot;terminal&quot; (default)</dd> 
<dt><b>--disassembler-options</b>=<i>options</i></dt> 
<dd>Pass target specific disassembler options</dd> 
<dt><b>--disassemble</b></dt> 
<dd>Disassemble all executable sections found in the input files</dd> 
<dt><b>--dwarf=</b>&lt;value&gt;</dt> 
<dd>Dump the specified DWARF debug sections. The only supported value is 'frames'</dd> 
<dt><b>--dynamic-reloc</b></dt> 
<dd>Display the dynamic relocation entries in the file</dd> 
<dt><b>--dynamic-syms</b></dt> 
<dd>Display the contents of the dynamic symbol table</dd> 
<dt><b>-D</b></dt> 
<dd>Alias for <b>--disassemble-all</b></dd> 
<dt><b>-d</b></dt> 
<dd>Alias for <b>--disassemble</b></dd> 
<dt><b>--fault-map-section</b></dt> 
<dd>Display the content of the fault map section</dd> 
<dt><b>--file-headers</b></dt> 
<dd>Display the contents of the overall file header</dd> 
<dt><b>--full-contents</b></dt> 
<dd>Display the content of each section</dd> 
<dt><b>-f</b></dt> 
<dd>Alias for <b>--file-headers</b></dd> 
<dt><b>--headers</b></dt> 
<dd>Alias for <b>--section-headers</b></dd> 
<dt><b>--help</b></dt> 
<dd>Display available options (<b>--help-hidden</b> for more)</dd> 
<dt><b>-h</b></dt> 
<dd>Alias for <b>--section-headers</b></dd> 
<dt><b>-j</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--section</b></dd> 
<dt><b>--line-numbers</b></dt> 
<dd>When disassembling, display source line numbers. Implies <b>--disassemble</b></dd> 
<dt><b>-l</b></dt> 
<dd>Alias for <b>--line-numbers</b></dd> 
<dt><b>--macho</b></dt> 
<dd>Use MachO specific object file parser</dd> 
<dt><b>--mattr</b>=<i>a1</i>,+a2,-a3,...</dt> 
<dd>Target specific attributes (<b>--mattr</b>=<i>help</i> for details)</dd> 
<dt><b>--mcpu</b>=<i>cpu-name</i></dt> 
<dd>Target a specific cpu type (<b>--mcpu</b>=<i>help</i> for details)</dd> 
<dt><b>-mllvm</b> &lt;arg&gt;</dt> 
<dd>Specify an argument to forward to LLVM's CommandLine library</dd> 
<dt><b>-M</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--disassembler-options=</b></dd> 
<dt><b>-m</b></dt> 
<dd>Alias for <b>--macho</b></dd> 
<dt><b>--no-addresses</b></dt> 
<dd>Alias for <b>--no-leading-addr</b></dd> 
<dt><b>--no-debuginfod</b></dt> 
<dd>Don't use debuginfod to find debug files</dd> 
<dt><b>--no-leading-addr</b></dt> 
<dd>When disassembling, do not print leading addresses for instructions or inline relocations</dd> 
<dt><b>--no-print-imm-hex</b></dt> 
<dd>Do not use hex format for immediate values</dd> 
<dt><b>--no-show-raw-insn</b></dt> 
<dd>When disassembling instructions, do not print the instruction bytes.</dd> 
<dt><b>--offloading</b></dt> 
<dd>Display the content of the offloading section</dd> 
<dt><b>--prefix-strip</b>=<i>prefix</i></dt> 
<dd>Strip out initial directories from absolute paths. No effect without <b>--prefix</b></dd> 
<dt><b>--prefix</b>=<i>prefix</i></dt> 
<dd>Add prefix to absolute paths</dd> 
<dt><b>--pretty-pgo-analysis-map</b></dt> 
<dd>Display PGO analysis values with formatting rather than raw numbers</dd> 
<dt><b>--print-imm-hex</b></dt> 
<dd>Use hex format for immediate values (default)</dd> 
<dt><b>--private-headers</b></dt> 
<dd>Display format specific file headers</dd> 
<dt><b>-p</b></dt> 
<dd>Alias for <b>--private-headers</b></dd> 
<dt><b>--raw-clang-ast</b></dt> 
<dd>Dump the raw binary contents of the clang AST section</dd> 
<dt><b>--reloc</b></dt> 
<dd>Display the relocation entries in the file</dd> 
<dt><b>-R</b></dt> 
<dd>Alias for <b>--dynamic-reloc</b></dd> 
<dt><b>-r</b></dt> 
<dd>Alias for <b>--reloc</b></dd> 
<dt><b>--section-headers</b></dt> 
<dd>Display summaries of the headers for each section.</dd> 
<dt><b>--section=</b>&lt;value&gt;</dt> 
<dd>Operate on the specified sections only. With <b>--macho</b> dump segment,section</dd> 
<dt><b>--show-all-symbols</b></dt> 
<dd>Show all symbols during disassembly, even if multiple symbols are defined at the same location</dd> 
<dt><b>--show-lma</b></dt> 
<dd>Display LMA column when dumping ELF section headers</dd> 
<dt><b>--source</b></dt> 
<dd>When disassembling, display source interleaved with the disassembly. Implies <b>--disassemble</b></dd>
</dl>
<p><b>--start-address</b>=<i>address</i> Set the start address for disassembling, printing relocations and printing symbols</p>
<dl> 
<dt><b>--stop-address</b>=<i>address</i></dt> 
<dd>Set the stop address for disassembling, printing relocations and printing symbols</dd> 
<dt><b>--symbol-description</b></dt> 
<dd>Add symbol description for disassembly. This option is for XCOFF files only</dd> 
<dt><b>--symbolize-operands</b></dt> 
<dd>Symbolize instruction operands when disassembling</dd> 
<dt><b>--syms</b></dt> 
<dd>Display the symbol table</dd> 
<dt><b>-S</b></dt> 
<dd>Alias for <b>--source</b></dd> 
<dt><b>-s</b></dt> 
<dd>Alias for <b>--full-contents</b></dd> 
<dt><b>--traceback-table</b></dt> 
<dd>Decode traceback table in disassembly. Implies <b>--disassemble</b>. This option is for XCOFF files only</dd> 
<dt><b>--triple=</b>&lt;value&gt;</dt> 
<dd>Target triple to disassemble for, see <b>--version</b> for available targets</dd> 
<dt><b>-T</b></dt> 
<dd>Alias for <b>--dynamic-syms</b></dd> 
<dt><b>-t</b></dt> 
<dd>Alias for <b>--syms</b></dd> 
<dt><b>--unwind-info</b></dt> 
<dd>Display unwind information</dd> 
<dt><b>-u</b></dt> 
<dd>Alias for <b>--unwind-info</b></dd> 
<dt><b>--version</b></dt> 
<dd>Display the version of this program</dd> 
<dt><b>-v</b></dt> 
<dd>Alias for <b>--version</b></dd> 
<dt><b>--wide</b></dt> 
<dd>Ignored for compatibility with GNU objdump</dd> 
<dt><b>--x86-asm-syntax</b>=<i>att</i></dt> 
<dd>Emit AT&amp;T-style disassembly</dd> 
<dt><b>--x86-asm-syntax</b>=<i>intel</i></dt> 
<dd>Emit Intel-style disassembly</dd> 
<dt><b>-x</b></dt> 
<dd>Alias for <b>--all-headers</b></dd> 
<dt><b>-z</b></dt> 
<dd>Alias for <b>--disassemble-zeroes</b></dd>
</dl> <h3>llvm-objdump MachO Specific Options:</h3>
<dl> 
<dt><b>--arch=</b>&lt;value&gt;</dt> 
<dd>architecture(s) from a Mach-O file to dump</dd> 
<dt><b>--archive-member-offsets</b></dt> 
<dd>Print the offset to each archive member for Mach-O archives (requires <b>--macho</b> and <b>--archive-headers</b>)</dd> 
<dt><b>--bind</b></dt> 
<dd>Display mach-o binding info</dd> 
<dt><b>--chained-fixups</b></dt> 
<dd>Print chained fixup information (requires <b>--macho</b>)</dd> 
<dt><b>--data-in-code</b></dt> 
<dd>Print the data in code table for Mach-O objects (requires <b>--macho</b>)</dd> 
<dt><b>--dis-symname</b> &lt;value&gt;</dt> 
<dd>disassemble just this symbol's instructions (requires <b>--macho</b>)</dd> 
<dt><b>--dsym=</b>&lt;value&gt;</dt> 
<dd>Use .dSYM file for debug info</dd> 
<dt><b>--dyld-info</b></dt> 
<dd>Print bind and rebase information used by dyld to resolve external references in a final linked binary (requires <b>--macho</b>)</dd> 
<dt><b>--dylib-id</b></dt> 
<dd>Print the shared library's id for the dylib Mach-O file (requires <b>--macho</b>)</dd> 
<dt><b>--dylibs-used</b></dt> 
<dd>Print the shared libraries used for linked Mach-O files (requires <b>--macho</b>)</dd> 
<dt><b>--exports-trie</b></dt> 
<dd>Display mach-o exported symbols</dd> 
<dt><b>--full-leading-addr</b></dt> 
<dd>Print full leading address</dd> 
<dt><b>--function-starts=</b>&lt;value&gt;</dt> 
<dd>Print the function starts table for Mach-O objects. Options: addrs (default), names, both (requires <b>--macho</b>)</dd> 
<dt><b>-g</b></dt> 
<dd>Print line information from debug info if available</dd> 
<dt><b>--indirect-symbols</b></dt> 
<dd>Print indirect symbol table for Mach-O objects (requires <b>--macho</b>)</dd> 
<dt><b>--info-plist</b></dt> 
<dd>Print the info plist section as strings for Mach-O objects (requires <b>--macho</b>)</dd> 
<dt><b>--lazy-bind</b></dt> 
<dd>Display mach-o lazy binding info</dd> 
<dt><b>--link-opt-hints</b></dt> 
<dd>Print the linker optimization hints for Mach-O objects (requires <b>--macho</b>)</dd> 
<dt><b>--no-leading-headers</b></dt> 
<dd>Print no leading headers</dd>
</dl>
<p><b>--no-symbolic-operands</b> do not symbolic operands when disassembling (requires <b>--macho</b>)</p>
<dl> 
<dt><b>--non-verbose</b></dt> 
<dd>Print the info for Mach-O objects in non-verbose or numeric form (requires <b>--macho</b>)</dd> 
<dt><b>--objc-meta-data</b></dt> 
<dd>Print the Objective-C runtime meta data for Mach-O files (requires <b>--macho</b>)</dd> 
<dt><b>--private-header</b></dt> 
<dd>Display only the first format specific file header</dd> 
<dt><b>--rebase</b></dt> 
<dd>Display mach-o rebasing info</dd> 
<dt><b>--rpaths</b></dt> 
<dd>Print the runtime search paths for the Mach-O file (requires <b>--macho</b>)</dd> 
<dt><b>--universal-headers</b></dt> 
<dd>Print Mach-O universal headers (requires <b>--macho</b>)</dd> 
<dt><b>--weak-bind</b></dt> 
<dd>Display mach-o weak binding info</dd>
</dl>
<p>Pass @FILE as argument to read options from FILE.</p>
