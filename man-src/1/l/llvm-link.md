---

title: "llvm-link(1)"
name: "llvm-link"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-link/"
description: "llvm-link – LLVM bitcode linker"
---

<p>llvm-link – LLVM bitcode linker</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-link [options] filename …</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-link</b> takes several LLVM bitcode files and links them together into a single LLVM bitcode file. It writes the output file to standard output, unless the <b>-o</b> option is used to specify a filename.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-f</b></dt> 
<dd>Enable binary output on terminals. Normally, <b>llvm-link</b> will refuse to write raw bitcode output if the output stream is a terminal. With this option, <b>llvm-link</b> will write raw bitcode regardless of the output device.</dd>
</dl><dl> 
<dt><b>-o filename</b></dt> 
<dd>Specify the output file name. If <b>filename</b> is “<b>-</b>”, then <b>llvm-link</b> will write its output to standard output.</dd>
</dl><dl> 
<dt><b>-S</b></dt> 
<dd>Write output in LLVM intermediate language (instead of bitcode).</dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>If specified, <b>llvm-link</b> prints a human-readable version of the output bitcode file to standard error.</dd>
</dl><dl> 
<dt><b>--help</b></dt> 
<dd>Print a summary of command line options.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. Print information about what <b>llvm-link</b> is doing. This typically includes a message for each bitcode file linked in and for each library found.</dd>
</dl><dl> 
<dt><b>--override &lt;filename&gt;</b></dt> 
<dd>Adds the passed-in file to the link and overrides symbols that have already been declared with the definitions in the file that is passed in. This flag can be specified multiple times to have multiple files act as overrides. If a symbol is declared more than twice, the definition from the file declared last takes precedence.</dd>
</dl><dl> 
<dt><b>--import &lt;function:filename&gt;</b></dt> 
<dd>Specify a function that should be imported from the specified file for linking with ThinLTO. This option can be specified multiple times to import multiple functions.</dd>
</dl><dl> 
<dt><b>--summary-index &lt;filename&gt;</b></dt> 
<dd>Specify the path to a file containing the module summary index with the results of an earlier ThinLTO link. This option is required when <i>–import</i> is used.</dd>
</dl><dl> 
<dt><b>--internalize</b></dt> 
<dd>Internalize the linked symbols.</dd>
</dl><dl> 
<dt><b>--disable-debug-info-type-map</b></dt> 
<dd>Disables the use of a uniquing type map for debug info.</dd>
</dl><dl> 
<dt><b>--only-needed</b></dt> 
<dd>Link only needed symbols.</dd>
</dl><dl> 
<dt><b>--disable-lazy-loading</b></dt> 
<dd>Disable lazy module loading.</dd>
</dl><dl> 
<dt><b>--suppress-warnings</b></dt> 
<dd>Suppress all linker warnings.</dd>
</dl><dl> 
<dt><b>--preserve-bc-uselistorder</b></dt> 
<dd>Preserve the use-list order when writing LLVM bitcode.</dd>
</dl><dl> 
<dt><b>--preserve-ll-uselistorder</b></dt> 
<dd>Preserve the use-list order when writing LLVM assembly.</dd>
</dl><dl> 
<dt><b>--ignore-non-bitcode</b></dt> 
<dd>Do not error out when a non-bitcode file is encountered while processing an archive.</dd>
</dl><h2>EXIT STATUS</h2>
<p>If <b>llvm-link</b> succeeds, it will exit with 0. Otherwise, if an error occurs, it will exit with a non-zero value.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
