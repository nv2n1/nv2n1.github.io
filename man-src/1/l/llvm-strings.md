---
title: "llvm-strings(1)"
name: "llvm-strings"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-strings/"
description: "llvm-strings – print strings"
---

<p>llvm-strings – print strings</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-strings [options] [input…]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-strings</b> is a tool intended as a drop-in replacement for GNU’s <b>strings</b>, which looks for printable strings in files and writes them to the standard output stream. A printable string is any sequence of four (by default) or more printable ASCII characters. The end of the file, or any other byte, terminates the current sequence.</p>
<p><b>llvm-strings</b> looks for strings in each <b>input</b> file specified. Unlike GNU <b>strings</b> it looks in the entire input file, regardless of file format, rather than restricting the search to certain sections of object files. If “<b>-</b>” is specified as an <b>input</b>, or no <b>input</b> is specified, the program reads from the standard input stream.</p> <h2>EXAMPLE</h2> 
<pre>$ cat input.txt
bars
foo
wibble blob
$ llvm-strings input.txt
bars
wibble blob
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>--all, -a</b></dt> 
<dd>Silently ignored. Present for GNU <b>strings</b> compatibility.</dd>
</dl><dl> 
<dt><b>--bytes=&lt;length&gt;, -n</b></dt> 
<dd>Set the minimum number of printable ASCII characters required for a sequence of bytes to be considered a string. The default value is 4.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>Display a summary of command line options.</dd>
</dl><dl> 
<dt><b>--print-file-name, -f</b></dt> 
<dd>Display the name of the containing file before each string. <p>Example:</p> </dd>
</dl> 
<pre>$ llvm-strings --print-file-name test.o test.elf
test.o: _Z5hellov
test.o: some_bss
test.o: test.cpp
test.o: main
test.elf: test.cpp
test.elf: test2.cpp
test.elf: _Z5hellov
test.elf: main
test.elf: some_bss
</pre>
<dl> 
<dt><b>--radix=&lt;radix&gt;, -t</b></dt> 
<dd>Display the offset within the file of each string, before the string and using the specified radix. Valid <b>&lt;radix&gt;</b> values are <b>o</b>, <b>d</b> and <b>x</b> for octal, decimal and hexadecimal respectively. <p>Example:</p> </dd>
</dl> 
<pre>$ llvm-strings --radix=o test.o
    1054 _Z5hellov
    1066 .rela.text
    1101 .comment
    1112 some_bss
    1123 .bss
    1130 test.cpp
    1141 main
$ llvm-strings --radix=d test.o
    556 _Z5hellov
    566 .rela.text
    577 .comment
    586 some_bss
    595 .bss
    600 test.cpp
    609 main
$ llvm-strings -t x test.o
    22c _Z5hellov
    236 .rela.text
    241 .comment
    24a some_bss
    253 .bss
    258 test.cpp
    261 main
</pre>
<dl> 
<dt><b>--version</b></dt> 
<dd>Display the version of the <b>llvm-strings</b> executable.</dd>
</dl><dl> 
<dt><b>@&lt;FILE&gt;</b></dt> 
<dd>Read command-line options from response file <b>&lt;FILE&gt;</b>.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-strings</b> exits with a non-zero exit code if there is an error. Otherwise, it exits with code 0.</p> <h2>BUGS</h2>
<p>To report bugs, please visit &lt;&lt;https://github.com/llvm/llvm-project/labels/tools:llvm-strings/&gt;&gt;.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
