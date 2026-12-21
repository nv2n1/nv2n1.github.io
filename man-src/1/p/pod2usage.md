---

title: "pod2usage(1)"
name: "pod2usage"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2usage/"
description: "pod2usage – print usage messages from embedded pod docs in files"
---

<p>pod2usage – print usage messages from embedded pod docs in files</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>pod2usage</b></dt> 
<dd>[<b>-help</b>] [<b>-man</b>] [<b>-exit</b> <i>exitval</i>] [<b>-output</b> <i>outfile</i>] [<b>-verbose</b> <i>level</i>] [<b>-pathlist</b> <i>dirlist</i>] [<b>-formatter</b> <i>module</i>] [<b>-utf8</b>] <i>file</i></dd>
</dl><h2>OPTIONS AND ARGUMENTS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints a brief help message and exit.</dd> 
<dt><b>-man</b></dt> 
<dd>Prints this command's manual page and exit.</dd> 
<dt><b>-exit</b> <i>exitval</i></dt> 
<dd>The exit status value to return.</dd> 
<dt><b>-output</b> <i>outfile</i></dt> 
<dd>The output file to print to. If the special names &quot;-&quot; or &quot;&gt;&amp;1&quot; or &quot;&gt;&amp;STDOUT&quot; are used then standard output is used. If &quot;&gt;&amp;2&quot; or &quot;&gt;&amp;STDERR&quot; is used then standard error is used.</dd> 
<dt><b>-verbose</b> <i>level</i></dt> 
<dd>The desired level of verbosity to use:  <pre>    1 : print SYNOPSIS only
    2 : print SYNOPSIS sections and any OPTIONS/ARGUMENTS sections
    3 : print the entire manpage (similar to running pod2text)
    </pre> </dd> 
<dt><b>-pathlist</b> <i>dirlist</i></dt> 
<dd>Specifies one or more directories to search for the input file if it was not supplied with an absolute path. Each directory path in the given list should be separated by a ':' on Unix (';' on MSWin32 and DOS).</dd> 
<dt><b>-formatter</b> <i>module</i></dt> 
<dd>Which text formatter to use. Default is Pod::Text. An alternative would be e.g. Pod::Text::Termcap.</dd> 
<dt><b>-utf8</b></dt> 
<dd>This option assumes that the formatter (see above) understands the option &quot;utf8&quot;. It turns on generation of utf8 output.</dd> 
<dt><i>file</i></dt> 
<dd>The pathname of a file containing pod documentation to be output in usage message format. If omitted, standard input is read - but the output is then formatted with Pod::Text only - unless a specific formatter has been specified with <b>-formatter</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>pod2usage</b> will read the given input file looking for pod documentation and will print the corresponding usage message. If no input file is specified then standard input is read.</p>
<p><b>pod2usage</b> invokes the <b>pod2usage()</b> function in the <b>Pod::Usage</b> module. Please see &quot;<b>pod2usage()</b>&quot; in Pod::Usage.</p> <h2>SEE ALSO</h2>
<p>Pod::Usage, pod2text, Pod::Text, Pod::Text::Termcap, perldoc</p> <h2>AUTHOR</h2>
<p>Please report bugs using &lt;http://rt.cpan.org&gt;.</p>
<p>Brad Appleton &lt;bradapp@enteract.com&gt;</p>
<p>Based on code for <b><a href="/docs/linux/man/1-pod2text/">pod2text</a>(1)</b> written by Tom Christiansen &lt;tchrist@mox.perl.com&gt;</p>
