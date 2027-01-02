---
title: "VistaIOReportBadArgs(3)"
name: "vistaioreportbadargs"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioreportbadargs/"
description: "VistaIOReportBadArgs – report unrecognized command line arguments"
---

<p>VistaIOReportBadArgs – report unrecognized command line arguments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
void VistaIOReportBadArgs (argc, argv)
int argc;
char *argv;</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>argc</i></dt> 
<dd>Specifies the number of unrecognized command line arguments.</dd> 
<dt><i>argv</i></dt> 
<dd>Specifies a vector of unrecognized command line arguments.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOReportBadArgs</b> is usually called after <b>VistaIOParseCommand</b> has indicated a problem parsing command line arguments. It prints a message listing those arguments that <b>VistaIOParseCommand</b> could not comprehend.</p>
<p><b>VistaIOParseCommand</b> leaves the program name and any unrecognized arguments in the first <i>argc</i> entries of the <i>argv</i> vector. <b>VistaIOReportBadArgs</b> finds them there: it assumes that <i>argv</i>[0] contains the program's name, and that <i>argv</i>[1] through <i>argv</i>[<i>argc</i> - 1] are the arguments that could not be parsed. The message it prints to the standard error stream is of the form:</p>

<p><i>program</i><b>: Unrecognized arguments: </b><i>arg1 arg2</i> ...</p>
<p>where <i>program</i> is the first element of <i>argv</i> and <i>arg1</i>, <i>arg2</i>, etc. are the remaining elements.</p> <h2>EXAMPLES</h2>
<p>The following code fragment parses command line arguments using <b>VistaIOParseCommand</b>. Any arguments not recognized by <b>VistaIOParseCommand</b> are then parsed by some other means (e.g., by <b>XtDisplayInitialize</b>(3Xt)). Finally, if any arguments remain, having not been recognized during either parsing, they are printed along with information on the valid program options.</p>

<pre><b>#include &lt;vistaio.h&gt;</b></pre>
<pre><b>static VistaIOOptionDescRec options[] = { /* option table entries */ };</b></pre>
<pre><b>int main (int argc, char *argv)</b>
<b>{</b></pre> <pre>if (! VistaIOParseCommand (VistaIONumber (options), options, &amp; argc, argv))</pre> <pre>goto Usage;</pre> <pre>Parse arguments remaining in argv[1] ... argv[argc - 1].</pre>
<pre><b>if (argc &gt; 1) {</b></pre> <pre>VistaIOReportBadArgs (argc, argv);</pre> <pre>Usage:</pre> <pre>VistaIOReportUsage (argv[0], VistaIONumber (options), options, NULL);
fprintf (stderr, &quot;    plus any X Windows options.\n\n&quot;);
exit (1);</pre> <pre>}</pre>
<pre>...</pre> <pre><b>}</b></pre> <h2>SEE ALSO</h2>
<p><b>VistaIOParseCommand</b>(3), <b>VistaIOReportUsage</b>(3), <b>VistaIOoption</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
