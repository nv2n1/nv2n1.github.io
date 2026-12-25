---

title: "llvm-dis(1)"
name: "llvm-dis"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-dis/"
description: "llvm-dis – LLVM disassembler"
---

<p>llvm-dis – LLVM disassembler</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-dis [options] [filename]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llvm-dis</b> command is the LLVM disassembler. It takes an LLVM bitcode file and converts it into human-readable LLVM assembly language.</p>
<p>If filename is omitted or specified as <b>-</b>, <b>llvm-dis</b> reads its input from standard input.</p>
<p>If the input is being read from standard input, then <b>llvm-dis</b> will send its output to standard output by default. Otherwise, the output will be written to a file named after the input file, with a <b>.ll</b> suffix added (any existing <b>.bc</b> suffix will first be removed). You can override the choice of output file using the <b>-o</b> option.</p> <h2>OPTIONS</h2>
<p><b>-f</b></p> <p>Enable binary output on terminals. Normally, <b>llvm-dis</b> will refuse to write raw bitcode output if the output stream is a terminal. With this option, <b>llvm-dis</b> will write raw bitcode regardless of the output device.</p><p><b>-help</b></p> <p>Print a summary of command line options.</p><p><b>-o</b> <i>filename</i></p> <p>Specify the output file name. If <i>filename</i> is -, then the output is sent to standard output.</p><h2>EXIT STATUS</h2>
<p>If <b>llvm-dis</b> succeeds, it will exit with 0. Otherwise, if an error occurs, it will exit with a non-zero value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-llvm-as/">llvm-as</a>(1) &lt;llvm-as.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
