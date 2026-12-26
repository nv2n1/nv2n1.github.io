---
title: "llvm-symbolizer(1)"
name: "llvm-symbolizer"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-symbolizer/"
description: "llvm-symbolizer – convert addresses into source code locations"
---

<p>llvm-symbolizer – convert addresses into source code locations</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-symbolizer [options]
  [addresses…]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-symbolizer</b> reads input names and addresses from the command-line and prints corresponding source code locations to standard output. It can also symbolize logs containing Symbolizer Markup &lt;&gt; via <b>--filter-markup</b>. Addresses may be specified as numbers or symbol names.</p>
<p>If no address is specified on the command-line, it reads the addresses from standard input. If no input name is specified on the command-line, but addresses are, the first address value is treated as an input name. If an input value is not recognized, it reports that source information is not found.</p>
<p>Input names can be specified together with the addresses either on standard input or as positional arguments on the command-line. By default, input names are interpreted as object file paths. However, prefixing a name with <b>BUILDID:</b> states that it is a hex build ID rather than a path. This will look up the corresponding debug binary. For consistency, prefixing a name with <b>FILE:</b> explicitly states that it is an object file path (the default).</p>
<p>A positional argument or standard input value can be preceded by “DATA” or “CODE” to indicate that the address should be symbolized as data or executable code respectively. If neither is specified, “CODE” is assumed. DATA is symbolized as address and symbol size rather than line number.</p>
<p><b>llvm-symbolizer</b> parses options from the environment variable <b>LLVM_SYMBOLIZER_OPTS</b> after parsing options from the command line. <b>LLVM_SYMBOLIZER_OPTS</b> is primarily useful for supplementing the command-line options when <b>llvm-symbolizer</b> is invoked by another program or runtime.</p> <h2>EXAMPLES</h2>
<p>All of the following examples use the following two source files as input. They use a mixture of C-style and C++-style linkage to illustrate how these names are printed differently (see <b>--demangle</b>).</p> 
<pre>// test.h
extern &quot;C&quot; inline int foz() {
  return 1234;
}
</pre>

<pre>// test.cpp
#include &quot;test.h&quot;
int bar=42;
int foo() {
  return bar;
}
int baz() {
  volatile int k = 42;
  return foz() + k;
}
int main() {
  return foo() + baz();
}
</pre>
<p>These files are built as follows:</p> 
<pre>$ clang -g test.cpp -o test.elf
$ clang -g -O2 test.cpp -o inlined.elf
</pre>
<p>Example 1 - addresses and object on command-line:</p> 
<pre>$ llvm-symbolizer --obj=test.elf 0x4004d0 0x400490
foz
/tmp/test.h:1:0
baz()
/tmp/test.cpp:11:0
</pre>
<p>Example 2 - addresses on standard input:</p> 
<pre>$ cat addr.txt
0x4004a0
0x400490
0x4004d0
$ llvm-symbolizer --obj=test.elf &lt; addr.txt
main
/tmp/test.cpp:15:0
baz()
/tmp/test.cpp:11:0
foz
/tmp/./test.h:1:0
</pre>
<p>Example 3 - object specified with address:</p> 
<pre>$ llvm-symbolizer &quot;test.elf 0x400490&quot; &quot;FILE:inlined.elf 0x400480&quot;
baz()
/tmp/test.cpp:11:0
foo()
/tmp/test.cpp:8:10
$ cat addr2.txt
FILE:test.elf 0x4004a0
inlined.elf 0x400480
$ llvm-symbolizer &lt; addr2.txt
main
/tmp/test.cpp:15:0
foo()
/tmp/test.cpp:8:10
</pre>
<p>Example 4 - BUILDID and FILE prefixes:</p> 
<pre>$ llvm-symbolizer &quot;FILE:test.elf 0x400490&quot; &quot;DATA BUILDID:123456789abcdef 0x601028&quot;
baz()
/tmp/test.cpp:11:0
bar
6295592 4
$ cat addr3.txt
FILE:test.elf 0x400490
DATA BUILDID:123456789abcdef 0x601028
$ llvm-symbolizer &lt; addr3.txt
baz()
/tmp/test.cpp:11:0
bar
6295592 4
</pre>
<p>Example 5 - CODE and DATA prefixes:</p> 
<pre>$ llvm-symbolizer --obj=test.elf &quot;CODE 0x400490&quot; &quot;DATA 0x601028&quot;
baz()
/tmp/test.cpp:11:0
bar
6295592 4
$ cat addr4.txt
CODE test.elf 0x4004a0
DATA inlined.elf 0x601028
$ llvm-symbolizer &lt; addr4.txt
main
/tmp/test.cpp:15:0
bar
6295592 4
</pre>
<p>Example 6 - path-style options:</p>
<p>This example uses the same source file as above, but the source file’s full path is /tmp/foo/test.cpp and is compiled as follows. The first case shows the default absolute path, the second –basenames, and the third shows –relativenames.</p> 
<pre>$ pwd
/tmp
$ clang -g foo/test.cpp -o test.elf
$ llvm-symbolizer --obj=test.elf 0x4004a0
main
/tmp/foo/test.cpp:15:0
$ llvm-symbolizer --obj=test.elf 0x4004a0 --basenames
main
test.cpp:15:0
$ llvm-symbolizer --obj=test.elf 0x4004a0 --relativenames
main
foo/test.cpp:15:0
</pre>
<p>Example 7 - Addresses as symbol names:</p> 
<pre>$ llvm-symbolizer --obj=test.elf main
main
/tmp/test.cpp:14:0
$ llvm-symbolizer --obj=test.elf &quot;CODE foz&quot;
foz
/tmp/test.h:1:0
</pre>
<p>Example 8 - <b>--skip-line-zero</b> output for an address with no line correspondence (an address associated with line zero):</p> 
<pre>// test.c
int foo = 0;
int x = 1234;
int main() {
  if (x)
    return foo;
  else
    return x;
}
</pre>
<p>These files are built as follows:</p> 
<pre>$ clang -g -O2 -S test.c -o test.s
$ llvm-mc -filetype=obj -triple=x86_64-unknown-linux  test.s -o test.o
</pre>

<pre>$ llvm-symbolizer --obj=test.o --skip-line-zero 0xa
main
/tmp/test.c:5:7 (approximate)
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>--adjust-vma &lt;offset&gt;</b></dt> 
<dd>Add the specified offset to object file addresses when performing lookups. This can be used to perform lookups as if the object were relocated by the offset.</dd>
</dl><dl> 
<dt><b>--skip-line-zero</b></dt> 
<dd>If an address does not have an associated line number, use the last line number from the current sequence in the line-table. Such lines are labeled as “approximate” in the output as they may be misleading.</dd>
</dl><dl> 
<dt><b>--basenames, -s</b></dt> 
<dd>Print just the file’s name without any directories, instead of the absolute path.</dd>
</dl><dl> 
<dt><b>--build-id</b></dt> 
<dd>Look up the object using the given build ID, specified as a hexadecimal string. Mutually exclusive with <b>--obj</b>.</dd>
</dl><dl> 
<dt><b>--color [=&lt;always|auto|never&gt;]</b></dt> 
<dd>Specify whether to use color in <b>--filter-markup</b> mode. Defaults to <b>auto</b>, which detects whether standard output supports color. Specifying <b>--color</b> alone is equivalent to <b>--color=always</b>.</dd>
</dl><dl> 
<dt><b>--debug-file-directory &lt;path&gt;</b></dt> 
<dd>Provide a path to a directory with a <i>.build-id</i> subdirectory to search for debug information for stripped binaries. Multiple instances of this argument are searched in the order given.</dd>
</dl><dl> 
<dt><b>--debuginfod, --no-debuginfod</b></dt> 
<dd>Whether or not to try debuginfod lookups for debug binaries. Unless specified, debuginfod is only enabled if libcurl was compiled in (<b>LLVM_ENABLE_CURL</b>) and at least one server URL was provided by the environment variable <b>DEBUGINFOD_URLS</b>.</dd>
</dl><dl> 
<dt><b>--demangle, -C</b></dt> 
<dd>Print demangled function names, if the names are mangled (e.g. the mangled name <i>_Z3bazv</i> becomes <i>baz()</i>, whilst the non-mangled name <i>foz</i> is printed as is). Defaults to true.</dd>
</dl><dl> 
<dt><b>--dwp &lt;path&gt;</b></dt> 
<dd>Use the specified DWP file at <b>&lt;path&gt;</b> for any CUs that have split DWARF debug data.</dd>
</dl><dl> 
<dt><b>--fallback-debug-path &lt;path&gt;</b></dt> 
<dd>When a separate file contains debug data, and is referenced by a GNU debug link section, use the specified path as a basis for locating the debug data if it cannot be found relative to the object.</dd>
</dl><dl> 
<dt><b>--filter-markup</b></dt> 
<dd>Reads from standard input, converts contained Symbolizer Markup &lt;&gt; into human-readable form, and prints the results to standard output. The following markup elements are not yet supported:</dd>
</dl> <ul> <li><b>{{{hexdict}}}</b></li> <li><b>{{{dumpfile}}}</b></li>
</ul>
<p>The <b>{{{bt}}}</b> backtrace element reports frames using the following syntax:</p>
<p><b>#&lt;number&gt;[.&lt;inline&gt;] &lt;address&gt; &lt;function&gt; &lt;file&gt;:&lt;line&gt;:&lt;col&gt; (&lt;module&gt;+&lt;relative address&gt;)</b></p>
<p><b>&lt;inline&gt;</b> provides frame numbers for calls inlined into the caller corresponding to <b>&lt;number&gt;</b>. The inlined call numbers start at 1 and increase from callee to caller.</p>
<p><b>&lt;address&gt;</b> is an address inside the call instruction to the function. The address may not be the start of the instruction. <b>&lt;relative address&gt;</b> is the corresponding virtual offset in the <b>&lt;module&gt;</b> loaded at that address.</p><dl> 
<dt><b>--functions [=&lt;none|short|linkage&gt;], -f</b></dt> 
<dd>Specify the way function names are printed (omit function name, print short function name, or print full linkage name, respectively). Defaults to <b>linkage</b>.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>Show help and usage for this command.</dd>
</dl><dl> 
<dt><b>--inlining, --inlines, -i</b></dt> 
<dd>If a source code location is in an inlined function, prints all the inlined frames. This is the default.</dd>
</dl><dl> 
<dt><b>--no-inlines</b></dt> 
<dd>Don’t print inlined frames.</dd>
</dl><dl> 
<dt><b>--no-demangle</b></dt> 
<dd>Don’t print demangled function names.</dd>
</dl><dl> 
<dt><b>--obj &lt;path&gt;, --exe, -e</b></dt> 
<dd>Path to object file to be symbolized. If <b>-</b> is specified, read the object directly from the standard input stream. Mutually exclusive with <b>--build-id</b>.</dd>
</dl><dl> 
<dt><b>--output-style &lt;LLVM|GNU|JSON&gt;</b></dt> 
<dd>Specify the preferred output style. Defaults to <b>LLVM</b>. When the output style is set to <b>GNU</b>, the tool follows the style of GNU’s <b>addr2line</b>. The differences from the <b>LLVM</b> style are:</dd>
</dl> <ul> <li>Does not print the column of a source code location.</li> <li>Does not add an empty line after the report for an address.</li> <li>Does not replace the name of an inlined function with the name of the topmost caller when inlined frames are not shown.</li> <li>Prints an address’s debug-data discriminator when it is non-zero. One way to produce discriminators is to compile with clang’s -fdebug-info-for-profiling.</li>
</ul>

<dl> 
<dt><b><b>JSON</b> style provides a machine-readable output in JSON. If addresses are</b></dt> 
<dd>supplied via stdin, the output JSON will be a series of individual objects. Otherwise, all results will be contained in a single array.</dd>
</dl>
 
<pre>$ llvm-symbolizer --obj=inlined.elf 0x4004be 0x400486 -p
baz() at /tmp/test.cpp:11:18
 (inlined by) main at /tmp/test.cpp:15:0
foo() at /tmp/test.cpp:6:3
$ llvm-symbolizer --output-style=LLVM --obj=inlined.elf 0x4004be 0x400486 -p --no-inlines
main at /tmp/test.cpp:11:18
foo() at /tmp/test.cpp:6:3
$ llvm-symbolizer --output-style=GNU --obj=inlined.elf 0x4004be 0x400486 -p --no-inlines
baz() at /tmp/test.cpp:11
foo() at /tmp/test.cpp:6
$ clang -g -fdebug-info-for-profiling test.cpp -o profiling.elf
$ llvm-symbolizer --output-style=GNU --obj=profiling.elf 0x401167 -p --no-inlines
main at /tmp/test.cpp:15 (discriminator 2)
$ llvm-symbolizer --output-style=JSON --obj=inlined.elf 0x4004be 0x400486 -p
[
  {
    &quot;Address&quot;: &quot;0x4004be&quot;,
    &quot;ModuleName&quot;: &quot;inlined.elf&quot;,
    &quot;Symbol&quot;: [
      {
        &quot;Column&quot;: 18,
        &quot;Discriminator&quot;: 0,
        &quot;FileName&quot;: &quot;/tmp/test.cpp&quot;,
        &quot;FunctionName&quot;: &quot;baz()&quot;,
        &quot;Line&quot;: 11,
        &quot;StartAddress&quot;: &quot;0x4004be&quot;,
        &quot;StartFileName&quot;: &quot;/tmp/test.cpp&quot;,
        &quot;StartLine&quot;: 9
      },
      {
        &quot;Column&quot;: 0,
        &quot;Discriminator&quot;: 0,
        &quot;FileName&quot;: &quot;/tmp/test.cpp&quot;,
        &quot;FunctionName&quot;: &quot;main&quot;,
        &quot;Line&quot;: 15,
        &quot;StartAddress&quot;: &quot;0x4004be&quot;,
        &quot;StartFileName&quot;: &quot;/tmp/test.cpp&quot;,
        &quot;StartLine&quot;: 14
      }
    ]
  },
  {
    &quot;Address&quot;: &quot;0x400486&quot;,
    &quot;ModuleName&quot;: &quot;inlined.elf&quot;,
    &quot;Symbol&quot;: [
      {
        &quot;Column&quot;: 3,
        &quot;Discriminator&quot;: 0,
        &quot;FileName&quot;: &quot;/tmp/test.cpp&quot;,
        &quot;FunctionName&quot;: &quot;foo()&quot;,
        &quot;Line&quot;: 6,
        &quot;StartAddress&quot;: &quot;0x400486&quot;,
        &quot;StartFileName&quot;: &quot;/tmp/test.cpp&quot;,
        &quot;StartLine&quot;: 5
      }
    ]
  }
]
</pre>
<dl> 
<dt><b>--pretty-print, -p</b></dt> 
<dd>Print human-readable output. If <b>--inlining</b> is specified, the enclosing scope is prefixed by (inlined by). For JSON output, the option will cause JSON to be indented and split over new lines. Otherwise, the JSON output will be printed in a compact form.</dd>
</dl> 
<pre>$ llvm-symbolizer --obj=inlined.elf 0x4004be --inlining --pretty-print
baz() at /tmp/test.cpp:11:18
 (inlined by) main at /tmp/test.cpp:15:0
</pre>
<dl> 
<dt><b>--print-address, --addresses, -a</b></dt> 
<dd>Print address before the source code location. Defaults to false.</dd>
</dl> 
<pre>$ llvm-symbolizer --obj=inlined.elf --print-address 0x4004be
0x4004be
baz()
/tmp/test.cpp:11:18
main
/tmp/test.cpp:15:0
$ llvm-symbolizer --obj=inlined.elf 0x4004be --pretty-print --print-address
0x4004be: baz() at /tmp/test.cpp:11:18
 (inlined by) main at /tmp/test.cpp:15:0
</pre>
<dl> 
<dt><b>--print-source-context-lines &lt;N&gt;</b></dt> 
<dd>Print <b>N</b> lines of source context for each symbolized address.</dd>
</dl> 
<pre>$ llvm-symbolizer --obj=test.elf 0x400490 --print-source-context-lines=3
baz()
/tmp/test.cpp:11:0
10  :   volatile int k = 42;
11 &gt;:   return foz() + k;
12  : }
</pre>
<dl> 
<dt><b>--relativenames</b></dt> 
<dd>Print the file’s path relative to the compilation directory, instead of the absolute path. If the command-line to the compiler included the full path, this will be the same as the default.</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Print verbose address, line and column information.</dd>
</dl> 
<pre>$ llvm-symbolizer --obj=inlined.elf --verbose 0x4004be
baz()
  Filename: /tmp/test.cpp
  Function start filename: /tmp/test.cpp
  Function start line: 9
  Function start address: 0x4004b6
  Line: 11
  Column: 18
main
  Filename: /tmp/test.cpp
  Function start filename: /tmp/test.cpp
  Function start line: 14
  Function start address: 0x4004b0
  Line: 15
  Column: 18
</pre>
<dl> 
<dt><b>--version, -v</b></dt> 
<dd>Print version information for the tool.</dd>
</dl><dl> 
<dt><b>@&lt;FILE&gt;</b></dt> 
<dd>Read command-line options from response file <i>&lt;FILE&gt;</i>.</dd>
</dl><h2>WINDOWS/PDB SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--dia</b></dt> 
<dd>Use the Windows DIA SDK for symbolization. If the DIA SDK is not found, llvm-symbolizer will fall back to the native implementation.</dd>
</dl><h2>MACH-O SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--default-arch &lt;arch&gt;</b></dt> 
<dd>If a binary contains object files for multiple architectures (e.g. it is a Mach-O universal binary or an archive with architecture variants), symbolize the object file for a given architecture. You can also specify the architecture by writing <b>binary_name:arch_name</b> in the input (see example below). For archives, the format <b>archive.a(member.o):arch</b> is also supported. If the architecture is not specified, the address will not be symbolized. Defaults to empty string.</dd>
</dl> 
<pre>$ cat addr.txt
/tmp/mach_universal_binary:i386 0x1f84
/tmp/mach_universal_binary:x86_64 0x100000f24
/tmp/archive.a(member.o):ppc 0x1000
/tmp/archive.a(member.o):ppc64 0x2000
$ llvm-symbolizer &lt; addr.txt
_main
/tmp/source_i386.cc:8
_main
/tmp/source_x86_64.cc:8
_foo
/tmp/source_ppc.cc:12
_foo
/tmp/source_ppc64.cc:12
</pre>
<dl> 
<dt><b>--dsym-hint &lt;path/to/file.dSYM&gt;</b></dt> 
<dd>If the debug info for a binary isn’t present in the default location, look for the debug info at the .dSYM path provided via this option. This flag can be used multiple times.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-symbolizer</b> returns 0. Other exit codes imply an internal program error.</p> <h2>SEE ALSO</h2>
<p><b>llvm-addr2line(1) &lt;llvm-addr2line.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
