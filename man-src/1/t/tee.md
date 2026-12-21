---

title: "tee(1)"
name: "tee"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tee/"
description: "tee – read from standard input and write to standard output and files"
---

<p>tee – read from standard input and write to standard output and files</p> <h2>SYNOPSIS</h2>
<pre><code>tee [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Copy standard input to each FILE, and also to standard output.</p>
<dl> 
<dt><b>-a, --append</b></dt> 
<dd>append to the given FILEs, do not overwrite</dd> 
<dt><b>-i, --ignore-interrupts</b></dt> 
<dd>ignore interrupt signals</dd> 
<dt><b>-p</b></dt> 
<dd>operate in a more appropriate MODE with pipes</dd> 
<dt><b>--output-error[=MODE]</b></dt> 
<dd>set behavior on write error. See MODE below</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>MODE determines behavior with write errors on the outputs:</h3>
<dl> 
<dt>warn</dt> 
<dd>diagnose errors writing to any output</dd> 
<dt>warn-nopipe</dt> 
<dd>diagnose errors writing to any output not a pipe</dd> 
<dt>exit</dt> 
<dd>exit on error writing to any output</dd> 
<dt>exit-nopipe</dt> 
<dd>exit on error writing to any output not a pipe</dd>
</dl>
<p>The default MODE for the <b>-p</b> option is 'warn-nopipe'. With &quot;nopipe&quot; MODEs, exit immediately if all outputs become broken pipes. The default operation when <b>--output-error</b> is not specified, is to exit immediately on error writing to a pipe, and diagnose errors writing to non pipe outputs.</p> <h2>AUTHOR</h2>
<p>Written by Mike Parker, Richard M. Stallman, and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/tee&gt; <br/> or available locally via: info '(coreutils) tee invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
