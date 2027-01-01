---

title: "annotate-output(1)"
name: "annotate-output"
section: "1"
letter: "a"
url: "/docs/linux/man/1-annotate-output/"
description: "annotate-output – annotate program output with time and stream"
---

<p>annotate-output – annotate program output with time and stream</p> <h2>SYNOPSIS</h2>
<pre><code>annotate-output [options ...] [--] program [args ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>annotate-output</b> executes <i>program</i> with <i>args</i> as arguments and prepends printed lines with a format string followed by an indicator for the stream on which the line was printed followed by a colon and a single space. <br/> The stream indicators are <b>I</b> for information from <b>annotate-output</b> as well as <b>O</b> for STDOUT and <b>E</b> for STDERR from <i>program</i>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>+FORMAT</b></dt> 
<dd>A format string that may use the conversion specifiers from the <b><a href="/docs/linux/man/1-date/">date</a></b>(1)-utility. The printed string is separated from the following stream indicator by a single space. May be overridden by later options that specify the format string. <br/> Defaults to &quot;%H:%M:%S&quot;.</dd> 
<dt><b>--raw-date-format</b> <i>FORMAT</i></dt> 
<dd>A format string that may use the conversion specifiers from the <b><a href="/docs/linux/man/1-date/">date</a></b>(1)-utility. There is no separator between the printed string and the following stream indicator. May be overridden by later options that specify the format string.</dd> 
<dt><b>--</b></dt> 
<dd>Ends option parsing (unless it is itself an argument to an option).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>If <i>program</i> is invoked, the exit status of <b>annotate-output</b> shall be the exit status of <i>program</i>; otherwise, <b>annotate-output</b> shall exit with one of the following values:</p>
<dl> 
<dt>0</dt> 
<dd><b>-h</b> or <b>--help</b> was used.</dd> 
<dt>125</dt> 
<dd>An error occurred in <b>annotate-output</b>.</dd> 
<dt>126</dt> 
<dd><i>program</i> was found but could not be invoked.</dd> 
<dt>127</dt> 
<dd><i>program</i> could not be found or was not specified.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ annotate-output make
21:41:21 I: Started make
21:41:21 O: gcc -Wall program.c
21:43:18 E: program.c: Couldn't compile, and took me ages to find out
21:43:19 E: collect2: ld returned 1 exit status
21:43:19 E: make: *** [all] Error 1
21:43:19 I: Finished with exitcode 2</pre>
 <h2>CAVEATS AND BUGS</h2>
<p>Since STDOUT and STDERR are processed in parallel, it can happen that some lines received on STDOUT will show up before later-printed STDERR lines (and vice-versa). <br/> This is unfortunately very hard to fix with the current annotation strategy. A fix would involve switching to PTRACE'ing the process. Giving nice a (much) higher priority over <i>program</i> could however cause this behaviour to show up less frequently.</p>
<p><b>annotate-output</b> expects <i>program</i> to output (text) lines (as specified by POSIX) to STDOUT and STDERR. <br/> In particular, it leads to undefined behaviour when lines are printed that contain NUL bytes. It further may lead to undefined behaviour when lines are printed that contain bytes that do not form valid characters in the current locale.</p>
<p>When an interactive <i>program</i> asks for input, the question might not be shown until after you have answered it. This will give the impression that <i>program</i> has hung, while it has not.</p>
<p><b>annotate-output</b> is implemented as a script in the Shell Command Language. Shells typically set various (shell) variables when started and may set the `export` attribute on some of them. They further initialise (shell) variables from their own environment (as set by the caller of the shell respectively the caller of <b>annotate-output</b>) and set the `export` attribute on them. <br/> It follows from this, that when the caller of <b>annotate-output</b> wants to set the environment (variables) of <i>program</i>, they may get overridden or additional ones may get added by the shell. <br/> Further, environment variables are in principle allowed to have names (for example `.`) that are not valid shell variable names. POSIX does not specify whether or not such environment variables are exported to programs invoked from the shell. No assumptions can thus be made on whether such environment variables will be exported correctly or at all to <i>program</i>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1)</p>
 <h2>SUPPORT</h2>
<p><b>annotate-output</b> is community-supported (meaning: you'll need to fix it yourself). Patches are however appreciated, as is any feedback (positive or negative).</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Jeroen van Wolffelaar &lt;jeroen@wolffelaar.nl&gt; and can be redistributed under the terms of the GPL version 2. The <b>annotate-output</b> script itself was re-written by Johannes Schauer Marin Rodrigues &lt;josch@debian.org&gt; and can be redistributed under the terms of the Expat license.</p>
