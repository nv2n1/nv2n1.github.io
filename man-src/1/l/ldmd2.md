---
title: "ldmd2(1)"
name: "ldmd2"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldmd2/"
description: "LDMD2 – LLVM D Compiler (DMD-compatible driver)"
---

<p>LDMD2 – LLVM D Compiler (DMD-compatible driver)</p> <h2>DESCRIPTION</h2> <h3>LDC - the LLVM D compiler (1.42.0):</h3>
<dl> 
 
<dd>based on DMD v2.112.1 and LLVM 19.1.7 built with LDC - the LLVM D compiler (1.42.0) Default target: x86_64-pc-linux-gnu Host CPU: skylake https://dlang.org - https://wiki.dlang.org/LDC</dd> 
 
<dd>Registered Targets:</dd>
</dl>
<dl> 
<dt>aarch64</dt> 
<dd>- AArch64 (little endian)</dd> 
<dt>aarch64_32</dt> 
<dd>- AArch64 (little endian ILP32)</dd> 
<dt>aarch64_be</dt> 
<dd>- AArch64 (big endian)</dd> 
<dt>amdgcn</dt> 
<dd>- AMD GCN GPUs</dd> 
<dt>arm</dt> 
<dd>- ARM</dd> 
<dt>arm64</dt> 
<dd>- ARM64 (little endian)</dd> 
<dt>arm64_32</dt> 
<dd>- ARM64 (little endian ILP32)</dd> 
<dt>armeb</dt> 
<dd>- ARM (big endian)</dd> 
<dt>avr</dt> 
<dd>- Atmel AVR Microcontroller</dd> 
<dt>bpf</dt> 
<dd>- BPF (host endian)</dd> 
<dt>bpfeb</dt> 
<dd>- BPF (big endian)</dd> 
<dt>bpfel</dt> 
<dd>- BPF (little endian)</dd> 
<dt>hexagon</dt> 
<dd>- Hexagon</dd> 
<dt>lanai</dt> 
<dd>- Lanai</dd>
<dd>loongarch32 - 32-bit LoongArch loongarch64 - 64-bit LoongArch m68k - Motorola 68000 family mips - MIPS (32-bit big endian) mips64 - MIPS (64-bit big endian) mips64el - MIPS (64-bit little endian) mipsel - MIPS (32-bit little endian) msp430 - MSP430 [experimental] nvptx - NVIDIA PTX 32-bit nvptx64 - NVIDIA PTX 64-bit ppc32 - PowerPC 32 ppc32le - PowerPC 32 LE ppc64 - PowerPC 64 ppc64le - PowerPC 64 LE r600 - AMD GPUs HD2XXX-HD6XXX riscv32 - 32-bit RISC-V riscv64 - 64-bit RISC-V sparc - Sparc sparcel - Sparc LE sparcv9 - Sparc V9 systemz - SystemZ thumb - Thumb thumbeb - Thumb (big endian) ve - VE wasm32 - WebAssembly 32-bit wasm64 - WebAssembly 64-bit x86 - 32-bit X86: Pentium-Pro and above x86-64 - 64-bit X86: EM64T and AMD64 xcore - XCore xtensa - Xtensa 32</dd></dl> <h3>Usage:</h3>
<dl> 
 
<dd>ldmd2 [&lt;option&gt;...] &lt;file&gt;... ldmd2 [&lt;option&gt;...] <b>-run</b> &lt;file&gt; [&lt;arg&gt;...]</dd>
</dl> <h3>Where:</h3>
<dl> 
<dt>&lt;file&gt;</dt> 
<dd>D source file</dd> 
<dt>&lt;arg&gt;</dt> 
<dd>Argument to pass when running the resulting program</dd>
</dl> <h3>&lt;option&gt;:</h3>
<dl> 
<dt>@&lt;cmdfile&gt;</dt> 
<dd>read arguments from cmdfile</dd> 
<dt><b>-allinst</b></dt> 
<dd>generate code for all template instantiations</dd> 
<dt><b>-betterC</b></dt> 
<dd>omit generating some runtime information and helper functions</dd> 
<dt><b>-boundscheck</b>=<i>[on</i>|safeonly|off]</dt> 
<dd>bounds checks on, in @safe only, or off</dd> 
<dt><b>-c</b></dt> 
<dd>compile only, do not link</dd> 
<dt><b>-check</b>=<i>[assert</i>|bounds|in|invariant|out|switch][=[on|off]]</dt> 
<dd>enable or disable specific checks</dd> 
<dt><b>-checkaction</b>=<i>[D</i>|C|halt|context]</dt> 
<dd>behavior on assert/boundscheck/finalswitch failure</dd> 
<dt><b>-color</b></dt> 
<dd>turn colored console output on</dd> 
<dt><b>-color</b>=<i>[on</i>|off|auto]</dt> 
<dd>force colored console output on or off, or only when not redirected (default)</dd> 
<dt><b>-conf=</b>&lt;filename&gt;</dt> 
<dd>use config file at filename</dd> 
<dt><b>-cov</b></dt> 
<dd>do code coverage analysis</dd> 
<dt><b>-cov</b>=<i>ctfe</i></dt> 
<dd>include code executed during CTFE in coverage report</dd> 
<dt><b>-cov=</b>&lt;nnn&gt;</dt> 
<dd>require at least nnn% code coverage</dd> 
<dt><b>-D</b></dt> 
<dd>generate documentation</dd> 
<dt><b>-Dd</b>&lt;directory&gt;</dt> 
<dd>write documentation file to directory</dd> 
<dt><b>-Df</b>&lt;filename&gt;</dt> 
<dd>write documentation file to filename</dd> 
<dt><b>-d</b></dt> 
<dd>silently allow deprecated features and symbols</dd> 
<dt><b>-de</b></dt> 
<dd>issue an error when deprecated features or symbols are used (halt compilation)</dd> 
<dt><b>-dw</b></dt> 
<dd>issue a message when deprecated features or symbols are used (default)</dd> 
<dt><b>-debug</b></dt> 
<dd>compile in debug code</dd> 
<dt><b>-debug=</b>&lt;level&gt;</dt> 
<dd>compile in debug code &lt;= level</dd> 
<dt><b>-debug=</b>&lt;ident&gt;</dt> 
<dd>compile in debug code identified by ident</dd> 
<dt><b>-debuglib=</b>&lt;name&gt;</dt> 
<dd>set symbolic debug library to name</dd> 
<dt><b>-defaultlib=</b>&lt;name&gt;</dt> 
<dd>set default library to name</dd> 
<dt><b>-deps</b></dt> 
<dd>print module dependencies (imports/file/version/debug/lib)</dd> 
<dt><b>-deps=</b>&lt;filename&gt;</dt> 
<dd>write module dependencies to filename (only imports)</dd> 
<dt><b>-dllimport=</b>&lt;value&gt;</dt> 
<dd>Windows only: select symbols to dllimport (none/defaultLibsOnly/externalOnly/all)</dd> 
<dt><b>-edition[=</b>&lt;NNNN&gt;[&lt;filename&gt;]]</dt> 
<dd>set language edition to edition year, apply to &lt;filename&gt;</dd> 
<dt><b>-extern-std=</b>&lt;standard&gt;</dt> 
<dd>set C++ name mangling compatibility with &lt;standard&gt;</dd> 
<dt><b>-fIBT</b></dt> 
<dd>generate Indirect Branch Tracking code</dd> 
<dt><b>-fPIC</b></dt> 
<dd>generate position independent code</dd> 
<dt><b>-ftime-trace</b></dt> 
<dd>turn on compile time profiler, generate JSON file with results</dd> 
<dt><b>-ftime-trace-granularity=</b></dt> 
<dd>minimum time granularity (in microseconds) traced by time profiler (default: 500)</dd> 
<dt><b>-ftime-trace-file=</b>&lt;filename&gt;</dt> 
<dd>specify output file for <b>-ftime-trace</b></dd> 
<dt><b>-g</b></dt> 
<dd>add symbolic debug info</dd>
</dl>
<p><b>-gdwarf=</b>&lt;version&gt; add DWARF symbolic debug info</p>
<dl> 
<dt><b>-gf</b></dt> 
<dd>emit debug info for all referenced types</dd> 
<dt><b>-gs</b></dt> 
<dd>always emit stack frame</dd> 
<dt><b>-H</b></dt> 
<dd>generate 'header' file</dd> 
<dt><b>-Hd=</b>&lt;directory&gt;</dt> 
<dd>write 'header' file to directory</dd> 
<dt><b>-Hf=</b>&lt;filename&gt;</dt> 
<dd>write 'header' file to filename</dd> 
<dt><b>-HC[</b>=<i>[silent</i>|verbose]]</dt> 
<dd>write C++ 'header' equivalent to stdout</dd> 
<dt><b>-HCd=</b>&lt;directory&gt;</dt> 
<dd>write C++ 'header' file to directory</dd> 
<dt><b>-HCf=</b>&lt;filename&gt;</dt> 
<dd>write C++ 'header' file to filename instead of stdout</dd> 
<dt><b>--help</b></dt> 
<dd>print help and exit</dd> 
<dt><b>-I=</b>&lt;directory&gt;</dt> 
<dd>look for imports also in directory</dd>
</dl>
<p><b>-extI=</b>&lt;directory&gt; look for imports that are out of the currently compiling binary, used to set the module as DllImport</p>
<dl> 
<dt><b>-i[=</b>&lt;pattern&gt;]</dt> 
<dd>include imported modules in the compilation</dd> 
<dt><b>-identifiers=</b>&lt;table&gt;</dt> 
<dd>specify the non-ASCII tables for D identifiers</dd> 
<dt><b>-identifiers-importc=</b>&lt;table&gt;</dt> 
<dd>specify the non-ASCII tables for ImportC identifiers</dd> 
<dt><b>-ignore</b></dt> 
<dd>deprecated flag, unsupported pragmas are always ignored now</dd> 
<dt><b>-inline</b></dt> 
<dd>do function inlining</dd> 
<dt><b>-J=</b>&lt;directory&gt;</dt> 
<dd>look for string imports also in directory</dd> 
<dt><b>-L=</b>&lt;linkerflag&gt;</dt> 
<dd>pass linkerflag to link</dd> 
<dt><b>-lib</b></dt> 
<dd>generate library rather than object files</dd> 
<dt><b>-lowmem</b></dt> 
<dd>enable garbage collection for the compiler</dd> 
<dt><b>-m32</b></dt> 
<dd>generate 32 bit code</dd> 
<dt><b>-m64</b></dt> 
<dd>generate 64 bit code</dd> 
<dt><b>-main</b></dt> 
<dd>add default main() if not present already (e.g. for unittesting)</dd> 
<dt><b>-makedeps[=</b>&lt;filename&gt;]</dt> 
<dd>print dependencies in Makefile compatible format to filename or stdout</dd> 
<dt><b>-man</b></dt> 
<dd>open web browser on manual page</dd> 
<dt><b>-mcpu=</b>&lt;id&gt;</dt> 
<dd>generate instructions for architecture identified by 'id'</dd> 
<dt><b>-mcpu</b>=<i>[h</i>|help|?]</dt> 
<dd>list all architecture options</dd>
</dl>
<p><b>-mixin=</b>&lt;filename&gt; expand and save mixins to file specified by &lt;filename&gt;</p>
<dl> 
<dt><b>-mscrtlib=</b>&lt;libname&gt;</dt> 
<dd>MS C runtime library to reference from main/WinMain/DllMain</dd> 
<dt><b>-mv=</b>&lt;package.module&gt;=&lt;filespec&gt;</dt> 
<dd>use &lt;filespec&gt; as source file for &lt;package.module&gt;</dd> 
<dt><b>-noboundscheck</b></dt> 
<dd>no array bounds checking (deprecated, use <b>-boundscheck</b>=<i>off</i>)</dd> 
<dt><b>-nothrow</b></dt> 
<dd>assume no Exceptions will be thrown</dd> 
<dt><b>-O</b></dt> 
<dd>optimize</dd> 
<dt><b>-o-</b></dt> 
<dd>do not write object file</dd> 
<dt><b>-od=</b>&lt;directory&gt;</dt> 
<dd>write object &amp; library files to directory</dd> 
<dt><b>-of=</b>&lt;filename&gt;</dt> 
<dd>name output file to filename</dd> 
<dt><b>-op</b></dt> 
<dd>preserve source path for output files</dd> 
<dt><b>-oq</b></dt> 
<dd>write object files with fully qualified file names</dd> 
<dt><b>-P=</b>&lt;preprocessorflag&gt;</dt> 
<dd>pass preprocessorflag to C preprocessor</dd> 
<dt><b>-preview=</b>&lt;name&gt;</dt> 
<dd>enable an upcoming language change identified by 'name'</dd> 
<dt><b>-preview</b>=<i>[h</i>|help|?]</dt> 
<dd>list all upcoming language changes</dd> 
<dt><b>-profile</b></dt> 
<dd>profile runtime performance of generated code</dd> 
<dt><b>-release</b></dt> 
<dd>contracts and asserts are not emitted, and bounds checking is performed only in @safe functions</dd> 
<dt><b>-revert=</b>&lt;name&gt;</dt> 
<dd>revert language change identified by 'name'</dd> 
<dt><b>-revert</b>=<i>[h</i>|help|?]</dt> 
<dd>list all revertable language changes</dd> 
<dt><b>-run</b> &lt;srcfile&gt;</dt> 
<dd>compile, link, and run the program srcfile</dd> 
<dt><b>-shared</b></dt> 
<dd>generate shared library (DLL)</dd> 
<dt><b>-target=</b>&lt;triple&gt;</dt> 
<dd>use &lt;triple&gt; as &lt;arch&gt;-[&lt;vendor&gt;-]&lt;os&gt;[-&lt;cenv&gt;[-&lt;cppenv]]</dd> 
<dt><b>-transition=</b>&lt;name&gt;</dt> 
<dd>help with language change identified by 'name'</dd> 
<dt><b>-transition</b>=<i>[h</i>|help|?]</dt> 
<dd>list all language changes</dd> 
<dt><b>-unittest</b></dt> 
<dd>compile in unit tests</dd> 
<dt><b>-v</b></dt> 
<dd>verbose</dd> 
<dt><b>-vasm</b></dt> 
<dd>generate additional textual assembly files (*.s)</dd> 
<dt><b>-vcolumns</b></dt> 
<dd>print character (column) numbers in diagnostics</dd> 
<dt><b>-vdmd</b></dt> 
<dd>print the underlying LDC command line</dd> 
<dt><b>-verror-style</b>=<i>[digitalmars</i>|gnu|sarif]</dt> 
<dd>set the style for file/line number annotations on compiler messages</dd> 
<dt><b>-verror-supplements=</b>&lt;num&gt;</dt> 
<dd>limit the number of supplemental messages for each error (0 means unlimited)</dd> 
<dt><b>-verrors=</b>&lt;num&gt;</dt> 
<dd>limit the number of error/deprecation messages (0 means unlimited)</dd> 
<dt><b>-verrors</b>=<i>[context</i>|simple]</dt> 
<dd>set the verbosity of error messages</dd> 
<dt><b>-verrors</b>=<i>spec</i></dt> 
<dd>show errors from speculative compiles such as __traits(compiles,...)</dd> 
<dt><b>--version</b></dt> 
<dd>print compiler version and exit</dd> 
<dt><b>-version=</b>&lt;level&gt;</dt> 
<dd>compile in version code &gt;= level</dd> 
<dt><b>-version=</b>&lt;ident&gt;</dt> 
<dd>compile in version code identified by ident</dd> 
<dt><b>-vgc</b></dt> 
<dd>list all gc allocations including hidden ones</dd> 
<dt><b>-visibility=</b>&lt;value&gt;</dt> 
<dd>default visibility of symbols (default/hidden/public)</dd> 
<dt><b>-vtemplates</b>=<i>[list-instances]</i></dt> 
<dd>list statistics on template instantiations</dd> 
<dt><b>-vtls</b></dt> 
<dd>list all variables going into thread local storage</dd> 
<dt><b>-w</b></dt> 
<dd>warnings as errors (compilation will halt)</dd> 
<dt><b>-wi</b></dt> 
<dd>warnings as messages (compilation will continue)</dd> 
<dt><b>-X</b></dt> 
<dd>generate JSON file</dd> 
<dt><b>-Xf=</b>&lt;filename&gt;</dt> 
<dd>write JSON file to filename</dd>
</dl>
<p><b>-Xcc=</b>&lt;driverflag&gt; pass driverflag to linker driver (cc)</p>
<dl> 
 
<dd>based on DMD v2.112.1 and LLVM 19.1.7 built with LDC - the LLVM D compiler (1.42.0) Default target: x86_64-pc-linux-gnu Host CPU: skylake https://dlang.org - https://wiki.dlang.org/LDC</dd> 
 
<dd>Registered Targets:</dd>
</dl>
<dl> 
<dt>aarch64</dt> 
<dd>- AArch64 (little endian)</dd> 
<dt>aarch64_32</dt> 
<dd>- AArch64 (little endian ILP32)</dd> 
<dt>aarch64_be</dt> 
<dd>- AArch64 (big endian)</dd> 
<dt>amdgcn</dt> 
<dd>- AMD GCN GPUs</dd> 
<dt>arm</dt> 
<dd>- ARM</dd> 
<dt>arm64</dt> 
<dd>- ARM64 (little endian)</dd> 
<dt>arm64_32</dt> 
<dd>- ARM64 (little endian ILP32)</dd> 
<dt>armeb</dt> 
<dd>- ARM (big endian)</dd> 
<dt>avr</dt> 
<dd>- Atmel AVR Microcontroller</dd> 
<dt>bpf</dt> 
<dd>- BPF (host endian)</dd> 
<dt>bpfeb</dt> 
<dd>- BPF (big endian)</dd> 
<dt>bpfel</dt> 
<dd>- BPF (little endian)</dd> 
<dt>hexagon</dt> 
<dd>- Hexagon</dd> 
<dt>lanai</dt> 
<dd>- Lanai</dd>
<dd>loongarch32 - 32-bit LoongArch loongarch64 - 64-bit LoongArch m68k - Motorola 68000 family mips - MIPS (32-bit big endian) mips64 - MIPS (64-bit big endian) mips64el - MIPS (64-bit little endian) mipsel - MIPS (32-bit little endian) msp430 - MSP430 [experimental] nvptx - NVIDIA PTX 32-bit nvptx64 - NVIDIA PTX 64-bit ppc32 - PowerPC 32 ppc32le - PowerPC 32 LE ppc64 - PowerPC 64 ppc64le - PowerPC 64 LE r600 - AMD GPUs HD2XXX-HD6XXX riscv32 - 32-bit RISC-V riscv64 - 64-bit RISC-V sparc - Sparc sparcel - Sparc LE sparcv9 - Sparc V9 systemz - SystemZ thumb - Thumb thumbeb - Thumb (big endian) ve - VE wasm32 - WebAssembly 32-bit wasm64 - WebAssembly 64-bit x86 - 32-bit X86: Pentium-Pro and above x86-64 - 64-bit X86: EM64T and AMD64 xcore - XCore xtensa - Xtensa 32</dd></dl>
