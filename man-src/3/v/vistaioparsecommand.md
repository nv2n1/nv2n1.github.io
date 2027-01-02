---
title: "VistaIOParseCommand(3)"
name: "vistaioparsecommand"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioparsecommand/"
description: "VistaIOParseCommand – parse command line arguments"
---

<p>VistaIOParseCommand – parse command line arguments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOBoolean VistaIOParseCommand (noptions, options, argc, argv)
int noptions, *argc;
VistaIOOptionDescRec options[noptions];
char *argv;</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>noptions</i></dt> 
<dd>Specifies the number of entries in the table of option descriptors.</dd> 
<dt><i>options</i></dt> 
<dd>Specifies the location of the table of option descriptors.</dd> 
<dt><i>argc</i></dt> 
<dd>Specifies the number of command line arguments to be parsed, and returns the number of arguments that were not recognized as valid options.</dd> 
<dt><i>argv</i></dt> 
<dd>Specifies a vector of command line arguments to be parsed, and returns a vector of the arguments that were not recognized as valid options.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOParseCommand</b> parses command line arguments according to a table that describes valid command line options. The <b>VistaIOoption</b>(3) manual page describes this table's contents and specifies the forms that command line options may take. The <i>noptions</i> and <i>options</i> arguments specify the length and location of the table.</p>
<p>The <i>argc</i> and <i>argv</i> arguments to <b>VistaIOParseCommand</b> are normally identical to the parameters of the program's <b>main</b> function. (Note, however, that the address of <b>main</b>'s <i>argc</i> is passed rather than the actual value of <i>argc</i>.)</p>
<p><b>VistaIOParseCommand</b> uses the first command line argument, <i>argv</i>[0], in a call to <b>VistaIOSetProgramName</b>(3) to record the program's name for future error messages.</p>
<p>The remaining command line arguments are then processed sequentially from <i>argv</i>[1] through <i>argv</i>[*<i>argc</i> - 1]. An argument is examined to determine whether it is an initial substring of any option keyword defined in the options table. If so, arguments following the keyword may be parsed as values associated with the option. The values are stored at locations specified by the options table. If a variable number of values are associated with the option, <b>VistaIOParseCommand</b> will allocate a vector of the appropriate length for them. Following the value arguments, <b>VistaIOParseCommand</b> expects either another option keyword or the end of the list of command line arguments.</p>
<p>If <b>VistaIOParseCommand</b> encounters an argument that could be an option keyword (based on its position among the command line arguments) but that isn't among the keywords defined in the table, it merely passes over it without complaint. Any such arguments that are not recognized are returned to the caller (see ``RETURN VALUES'', below).</p>
<p><b>VistaIOParseCommand</b> checks that each required option appears once in the command line, and that each optional option appears at most once. If an option appears more than once, a message is printed and only values supplied with the last appearance of the option are retained. The options table entry for an optional option may specify the location of a <b>VistaIOBoolean</b> that is to be set to indicate whether the option was encountered. <b>VistaIOParseCommand</b> will set the <b>VistaIOBoolean</b> to <small><b>TRUE</b></small> if the option was encountered, and to <small><b>FALSE</b></small> otherwise.</p>
<p>In addition to the options specified by the options table, <b>VistaIOParseCommand</b> recognizes the option <b>-help</b>. When it encounters <b>-help</b>, <b>VistaIOParseCommand</b> ignores the remaining arguments on the command line, sets *<i>argc</i> to 1 to indicate that all arguments have been accounted for, and returns <small><b>FALSE</b></small> to indicate that the command line parse was not completed successfully. These returned indications normally cause the caller to print command usage information as shown in the code example below.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOParseCommand</b> returns <small><b>FALSE</b></small> if an option that appears among the command line arguments lacks the correct number of values of the appropriate form. It also returns <small><b>FALSE</b></small> if a required option is missing from the command line arguments. Finally, it returns <small><b>FALSE</b></small> if it encounters a <b>-help</b> option. Otherwise, <b>VistaIOParseCommand</b> returns <small><b>TRUE</b></small>. Thus, <small><b>TRUE</b></small> indicates that the command were parsed successfully by <b>VistaIOParseCommand</b> and that the program may continue on that basis.</p>
<p><b>VistaIOParseCommand</b> also returns a revised <i>argv</i> containing only the command line arguments that it did not recognize as valid options. In *<i>argc</i> it returns the number of such arguments. <b>VistaIOParseCommand</b> moves elements of the <i>argv</i> vector of strings so that all arguments that are not part of valid options are in the first *<i>argc</i> elements. At minimum, there will be one: the program's name. Others might be options that, for some reason, the programmer chooses not to handle with <b>VistaIOParseCommand</b> — e.g., X Windows parameters that must be given to <b>XtDisplayInitialize</b>(3Xt) instead.</p> <h2>EXAMPLES</h2>
<p>The following code fragment parses command line arguments using <b>VistaIOParseCommand</b>. Any arguments not recognized by <b>VistaIOParseCommand</b> are then parsed by some other means (e.g., by <b>XtDisplayInitialize</b>(3Xt)). Finally, if any arguments remain, having not been recognized during either parsing, they are printed along with information on the valid program options.</p>

<pre><b>#include &lt;vistaio.h&gt;</b></pre>
<pre><b>static VistaIOOptionDescRec options[] = { /* option table entries */ };</b></pre>
<pre><b>int main (int argc, char *argv)</b>
<b>{</b></pre> <pre>if (! VistaIOParseCommand (VistaIONumber (options), options, &amp; argc, argv))</pre> <pre>goto Usage;</pre> <pre>/* Parse arguments remaining in argv[1] ... argv[argc - 1]. */</pre>
<pre>...</pre>
<pre><b>if (argc &gt; 1) {</b></pre> <pre>VistaIOReportBadArgs (argc, argv);</pre> <pre>Usage:</pre> <pre>VistaIOReportUsage (argv[0], VistaIONumber (options), options, NULL);
fprintf (stderr, &quot;    plus any X Windows options.\n\n&quot;);
exit (1);</pre> <pre>}</pre>
<pre>...</pre> <pre><b>}</b></pre> <h2>SEE ALSO</h2>
<p><b>VistaIOReportBadArgs</b>(3), <b>VistaIOReportUsage</b>(3), <b>VistaIOIdentifyFiles</b>(3), <b>VistaIOoption</b>(3),</p>
 <h2>DIAGNOSTICS</h2>
<p><b>VistaIOParseCommand</b> reports errors in command line options by printing directly to the standard error stream. Error reports include the program name obtained from <i>argv</i>[0]. The following messages may be produced:</p>
<dl> 
<dt>``Duplicate -<i>option</i> option; ignoring all but last.''</dt> 
<dd>The specified option was found more than once on the command line.</dd> 
<dt>``Option -<i>option</i> has incorrect value <i>arg</i>.''</dt> 
<dd>One of the values associated with -<i>option</i> on the command line is <i>arg</i>, which is of the wrong form with respect to the type of value required.</dd> 
<dt>``Option -<i>option</i> requires <i>m</i> value(s); found only <i>n</i>.''</dt> 
<dd>The option keyword -<i>option</i> must be followed by <i>n</i> values on the command line. Only <i>m</i> were present, however.</dd> 
<dt>``Option -<i>option</i> must be specified.''</dt> 
<dd>The option -<i>option</i> is required but it was not present on the command line.</dd>
</dl>
<p>In addition, <b>VistaIOParseCommand</b> may invoke <b>VistaIOError</b> with the following message:</p>
<dl> 
<dt>``Parsing of command options with <i>type</i> values is not implemented.''</dt> 
<dd>Options, as described in the options table, must take values that are of type <b>VistaIOBit</b>, <b>VistaIOUByte</b>, <b>VistaIOSByte</b>, <b>VistaIOShort</b>, <b>VistaIOLong</b>, <b>VistaIOFloat</b>, <b>VistaIODouble</b>, <b>VistaIOBoolean</b>, or <b>VistaIOString</b>. <b>VistaIOParseCommand</b> encountered a table entry describing an option of type <i>type</i> instead.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
