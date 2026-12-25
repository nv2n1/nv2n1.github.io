---

title: "llvm-extract(1)"
name: "llvm-extract"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-extract/"
description: "llvm-extract – extract a function from an LLVM module"
---

<p>llvm-extract – extract a function from an LLVM module</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-extract [options] –func
    function-name [filename]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llvm-extract</b> command takes the name of a function and extracts it from the specified LLVM bitcode file. It is primarily used as a debugging tool to reduce test cases from larger programs that are triggering a bug.</p>
<p>In addition to extracting the bitcode of the specified function, <b>llvm-extract</b> will also remove unreachable global variables, prototypes, and unused types.</p>
<p>The <b>llvm-extract</b> command reads its input from standard input if filename is omitted or if filename is <b>-</b>. The output is always written to standard output, unless the <b>-o</b> option is specified (see below).</p> <h2>OPTIONS</h2>
<p><b>–alias</b> <i>alias-name</i></p> <p>Extract the alias named <i>function-name</i> from the LLVM bitcode. May be specified multiple times to extract multiple alias at once.</p><p><b>–ralias</b> <i>alias-regular-expr</i></p> <p>Extract the alias matching <i>alias-regular-expr</i> from the LLVM bitcode. All alias matching the regular expression will be extracted. May be specified multiple times.</p><p><b>–bb</b> <i>basic-block-specifier</i></p> <p>Extract basic blocks(s) specified in <i>basic-block-specifier</i>. May be specified multiple times. Each &lt;function:bb[;bb]&gt; specifier pair will create a function. If multiple basic blocks are specified in one pair, the first block in the sequence should dominate the rest.</p><p><b>–delete</b></p> <p>Delete specified Globals from Module.</p><p><b>-f</b></p> <p>Enable binary output on terminals. Normally, <b>llvm-extract</b> will refuse to write raw bitcode output if the output stream is a terminal. With this option, <b>llvm-extract</b> will write raw bitcode regardless of the output device.</p><p><b>–func</b> <i>function-name</i></p> <p>Extract the function named <i>function-name</i> from the LLVM bitcode. May be specified multiple times to extract multiple functions at once.</p><p><b>–rfunc</b> <i>function-regular-expr</i></p> <p>Extract the function(s) matching <i>function-regular-expr</i> from the LLVM bitcode. All functions matching the regular expression will be extracted. May be specified multiple times.</p><p><b>–glob</b> <i>global-name</i></p> <p>Extract the global variable named <i>global-name</i> from the LLVM bitcode. May be specified multiple times to extract multiple global variables at once.</p><p><b>–rglob</b> <i>glob-regular-expr</i></p> <p>Extract the global variable(s) matching <i>global-regular-expr</i> from the LLVM bitcode. All global variables matching the regular expression will be extracted. May be specified multiple times.</p><p><b>–keep-const-init</b></p> <p>Preserve the values of constant globals.</p><p><b>–recursive</b></p> <p>Recursively extract all called functions</p><p><b>-help</b></p> <p>Print a summary of command line options.</p><p><b>-o</b> <i>filename</i></p> <p>Specify the output filename. If filename is “-” (the default), then <b>llvm-extract</b> sends its output to standard output.</p><p><b>-S</b></p> <p>Write output in LLVM intermediate language (instead of bitcode).</p><h2>EXIT STATUS</h2>
<p>If <b>llvm-extract</b> succeeds, it will exit with 0. Otherwise, if an error occurs, it will exit with a non-zero value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bugpoint/">bugpoint</a>(1) &lt;bugpoint.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
