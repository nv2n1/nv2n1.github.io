---
title: "llvm-opt-report(1)"
name: "llvm-opt-report"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-opt-report/"
description: "llvm-opt-report – generate optimization report from YAML"
---

<p>llvm-opt-report – generate optimization report from YAML</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-opt-report [options] [input]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-opt-report</b> is a tool to generate an optimization report from YAML optimization record files.</p>
<p>You need to create an input YAML optimization record file before running <b>llvm-opt-report</b>.</p>
<p>It provides information on the execution time, memory usage, and other details of each optimization pass.</p> 
<pre>$ clang -c foo.c -o foo.o -O3 -fsave-optimization-record
</pre>
<p>Then, you create a report using the <b>llvm-opt-report</b> command with the YAML optimization record file <b>foo.opt.yaml</b> as input.</p> 
<pre>$ llvm-opt-report foo.opt.yaml -o foo.lst
</pre>
<p>foo.lst is the generated optimization report.</p> 
<pre>&lt; foo.c
 1          | void bar();
 2          | void foo() { bar(); }
 3          |
 4          | void Test(int *res, int *c, int *d, int *p, int n) {
 5          |   int i;
 6          |
 7          | #pragma clang loop vectorize(assume_safety)
 8     V4,1 |   for (i = 0; i &lt; 1600; i++) {
 9          |     res[i] = (p[i] == 0) ? res[i] : res[i] + d[i];
10          |   }
11          |
12  U16     |   for (i = 0; i &lt; 16; i++) {
13          |     res[i] = (p[i] == 0) ? res[i] : res[i] + d[i];
14          |   }
15          |
16 I        |   foo();
17          |
18          |   foo(); bar(); foo();
   I        |   ^
   I        |                 ^
19          | }
20          |
</pre>
<p>Symbols printed on the left side of the program indicate what kind of optimization was performed. The meanings of the symbols are as follows:</p> <ul> <li>I: The function is inlined.</li> <li>U: The loop is unrolled. The following number indicates the unroll factor.</li> <li>V: The loop is vectorized. The following numbers indicate the vector length and the interleave factor.</li>
</ul><p><b>Note:</b></p> <p>If a specific line of code is output twice, it means that the same optimization pass was applied to that line of code twice, and the pass was able to further optimize the code on the second iteration.</p><h2>OPTIONS</h2>
<p>If <b>input</b> is “<b>-</b>” or omitted, <b>llvm-opt-report</b> reads from standard input. Otherwise, it will read from the specified filename.</p>
<p>If the <b>-o</b> option is omitted, then <b>llvm-opt-report</b> will send its output to standard output. If the <b>-o</b> option specifies “<b>-</b>”, then the output will also be sent to standard output.</p> <dl> 
<dt><b>--help</b></dt> 
<dd>Display available options.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Display the version of this program.</dd>
</dl><dl> 
<dt><b>--format=&lt;string&gt;</b></dt> 
<dd>The format of the optimization record file. The Argument is one of the following:</dd>
</dl> <ul> <li>yaml</li> <li>bitstream</li>
</ul>
<dl> 
<dt><b>--no-demangle</b></dt> 
<dd>Do not demangle function names.</dd>
</dl><dl> 
<dt><b>-o=&lt;string&gt;</b></dt> 
<dd>Output file.</dd>
</dl><dl> 
<dt><b>-r=&lt;string&gt;</b></dt> 
<dd>Root for relative input paths.</dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>Do not include vectorization factors, etc.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-opt-report</b> returns 0 on success. Otherwise, an error message is printed to standard error, and the tool returns 1.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
