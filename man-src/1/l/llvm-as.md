---

title: "llvm-as(1)"
name: "llvm-as"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-as/"
description: "llvm-as – LLVM assembler"
---

<p>llvm-as – LLVM assembler</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-as [options] [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-as</b> is the LLVM assembler. It reads a file containing human-readable LLVM assembly language, translates it to LLVM bitcode, and writes the result into a file or to standard output.</p>
<p>If <i>filename</i> is omitted or is <b>-</b>, then <b>llvm-as</b> reads its input from standard input.</p>
<p>If an output file is not specified with the <b>-o</b> option, then <b>llvm-as</b> sends its output to a file or standard output by following these rules:</p> <ul> <li>If the input is standard input, then the output is standard output.</li> <li>If the input is a file that ends with <b>.ll</b>, then the output file is of the same name, except that the suffix is changed to <b>.bc</b>.</li> <li>If the input is a file that does not end with the <b>.ll</b> suffix, then the output file has the same name as the input file, except that the <b>.bc</b> suffix is appended.</li>
</ul><h2>OPTIONS</h2> <dl> 
<dt><b>-f</b></dt> 
<dd>Enable binary output on terminals. Normally, <b>llvm-as</b> will refuse to write raw bitcode output if the output stream is a terminal. With this option, <b>llvm-as</b> will write raw bitcode regardless of the output device.</dd> 
<dt><b>-help</b></dt> 
<dd>Print a summary of command line options.</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Specify the output file name. If <i>filename</i> is <b>-</b>, then <b>llvm-as</b> sends its output to standard output.</dd>
</dl><h2>EXIT STATUS</h2>
<p>If <b>llvm-as</b> succeeds, it will exit with 0. Otherwise, if an error occurs, it will exit with a non-zero value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-llvm-dis/">llvm-dis</a>(1) &lt;llvm-dis.html&gt;</b>, <a href="/docs/linux/man/1-as/">as</a>(1)</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
