---

title: "gdiffmk(1)"
name: "gdiffmk"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdiffmk/"
description: "gdiffmk – mark differences between groff/nroff/troff files"
---

<p>gdiffmk - mark differences between <i>groff</i>/<i>nroff</i>/<i>troff</i> files</p> <h2>Synopsis</h2>
<table> <tr> <td><code>gdiffmk</code></td> <td>[<b>-a </b><i>add-mark</i>] [<b>-c </b><i>change-mark</i>] [<b>-d </b><i>delete-mark</i>] [<b>-x </b><i>diff-command</i>] [<b>-D</b> [<b>-B</b>] [<b>-M</b> <i>mark1 mark2</i>]] [<b>--</b>] <i>file1</i> <i>file2</i> [<i>output-file</i>]</td> </tr>
</table><table> <tr> <td><code>gdiffmk</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>gdiffmk</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>gdiffmk</i> compares two <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7) documents, <i>file1</i> and <i>file2</i>, and writes another, derived from both, to the standard output stream (or <i>output-file</i>), adding margin character (<b>mc</b>) requests at places in the output where the input documents differ. <i>gdiffmk</i> does not interpret the source documents; it treats <i>roff</i> comments and nilpotent changes to formatting as meaningful. For example, it does not know that <b>\h'3m'</b>, <b>\h'(1 * 3m)'</b>, and <b>\h'3m+0'</b> all mean the same thing. If the <i>file1</i> or <i>file2</i> argument is “<b>-</b>”, <i>gdiffmk</i> reads the standard input stream for that input. If the <i>output</i> operand is present, <i>gdiffmk</i> writes output to a file of that name. If it is “<b>-</b>” or absent, <i>gdiffmk</i> writes output to the standard output stream. “<b>-</b>” cannot be both an input and output operand.</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message and <b>--version</b> shows version information; both exit afterward.</p>
<dl> 
<dt><b>-a </b><i>add-mark</i></dt> 
<dd>Annotate material absent from <i>file1</i> but present in <i>file2</i> with <i>add-mark</i> (default: “<b>+</b>”).</dd> 
<dt><b>-B</b></dt> 
<dd>Suppress <b>br</b> requests normally inserted by <b>-D</b> option. Use with caution; such requests are the only way to guarantee that deletions and small changes are marked.</dd> 
<dt><b>-c </b><i>change-mark</i></dt> 
<dd>Annotate material differing between <i>file1</i> and <i>file2</i> with <i>change-mark</i> (default: “<b>|</b>”).</dd> 
<dt><b>-d </b><i>delete-mark</i></dt> 
<dd>Annotate material present in <i>file1</i> but absent from <i>file2</i> with <i>delete-mark</i> (default: “<b>*</b>”).</dd> 
<dt><b>-D</b></dt> 
<dd>Mark changed and deleted material with surrounding delimiters.</dd> 
<dt><b>-M </b><i>mark1 mark2</i></dt> 
<dd>Use <i>mark1</i> (default: “<b>[[</b>”) and <i>mark2</i> (default: “<b>]]</b>”) as delimiters when using the <b>-D</b> option.</dd> 
<dt><b>-x </b><i>diff-command</i></dt> 
<dd>Use the <i>diff-command</i> program to perform the comparison of <i>file1</i> and <i>file2</i>. <i>diff-command</i> (default: <b>diff</b>) must accept GNU <i><a href="/docs/linux/man/1-diff/">diff</a></i>(1)'s <b>-D</b> extension option.</dd> 
<dt><b>--</b></dt> 
<dd>Treat all subsequent arguments as file names, even if they begin with “<b>-</b>”.</dd>
</dl> <h2>Exit status</h2>
<p><i>gdiffmk</i> exits with status <b>0</b> if the input files are the same; <b>1</b> if they differ; <b>2</b> upon a usage error; <b>3</b> if the system's <i><a href="/docs/linux/man/1-diff/">diff</a></i>(1) or <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1) commands do not support features <i>gdiffmk</i> requires; and <b>4</b> if the <i>output</i> argument is a duplicate of <i>file1</i> or <i>file2</i>.</p> <h2>Caveats</h2>
<p>The output is not necessarily compatible with all macro packages or preprocessors. A reliable workaround is to run <i>gdiffmk</i> on the output of the final preprocessor instead of the input source.</p>
<p><i>gdiffmk</i> relies on the <b>-D</b> option of GNU <i>diff</i> to make a merged “#ifdef” output format. Busybox <i>diff</i> is known to not support it. Also see the <b>-x </b><i>diff-command</i> option.</p> <h2>Authors</h2>
<p><i>gdiffmk</i> was written by <a href="mailto:MBianchi@Foveal.com">Mike Bianchi</a>, now retired. It is maintained by the <i>groff</i> developers.</p> <h2>See also</h2>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-nroff/">nroff</a></i>(1), <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7), <i><a href="/docs/linux/man/1-diff/">diff</a></i>(1)</p>
