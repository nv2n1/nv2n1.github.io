---
title: "VistaIOParseFilterCmd(3)"
name: "vistaioparsefiltercmd"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioparsefiltercmd/"
description: "VistaIOParseFilterCmd – parse command line options and filenames"
---

<p>VistaIOParseFilterCmd – parse command line options and filenames</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
void VistaIOParseFilterCmd (noptions, options, argc, argv, input, output)
int noptions, argc;
VistaIOOptionDescRec options[noptions];
char *argv;
FILE *input;
FILE *output;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>noptions</i></dt> 
<dd>Specifies the number of entries in the table of option descriptors.</dd> 
<dt><i>options</i></dt> 
<dd>Specifies the location of the table of option descriptors.</dd> 
<dt><i>argc</i></dt> 
<dd>Specifies the number of command line arguments to be parsed.</dd> 
<dt><i>argv</i></dt> 
<dd>Specifies a vector of command line arguments to be parsed.</dd> 
<dt><i>input</i></dt> 
<dd>Returns a pointer to the input file. The input file is set as specified in the command line, or else it defaults to the standard input stream. If <i>input</i> is <small><b>NULL</b></small>, then it is assumed that no input file is required. Note that the file is opened and ready for input when <b>VistaIOParseFilterCmd</b> returns.</dd> 
<dt><i>output</i></dt> 
<dd>Similar to <i>input</i>, except that it returns the output file, which defaults to the standard output stream.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOParseFilterCmd</b> is used to parse command line options and filenames for most Vista programs. It implements the standard Vista command line options <b>-help</b>, <b>-in</b>, and <b>-out</b>, and reports all errors in parsing or in attempting to open the input and output files. Its major limitation is that it allows at most one input file and one output file.</p>
<p>Options particular to a program are specified in a table given by the <i>noptions</i> and <i>options</i> arguments. See the <b>VistaIOoption</b>(3) manual page for the form of this table.</p>
<p>The <i>argc</i> and <i>argv</i> arguments to <b>VistaIOParseFilterCmd</b> are normally identical to the parameters of the program's <b>main</b> function.</p>
<p><b>VistaIOParseFilterCmd</b> uses the first command line argument, <i>argv</i>[0], in a call to <b>VistaIOSetProgramName</b>(3) to record the program's name for future error messages.</p>
<p>The remaining command line arguments are then processed sequentially. An argument is examined to determine whether it is an initial substring of any option keyword defined in the options table. If so, arguments following the keyword may be parsed as values associated with the option. The values are stored at locations specified by the options table.</p>
<p>In addition to the options specified by the options table, <b>VistaIOParseFilterCmd</b> recognizes the options <b>-help</b>, <b>-in</b>, and <b>-out</b>. When it encounters <b>-help</b>, <b>VistaIOParseFilterCmd</b> prints the command usage information and exits. The <b>-in</b> and <b>-out</b> arguments are used to identify input and output files, as is standard for Vista programs.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOParseCommand</b>(3), <b>VistaIOIdentifyFiles</b>(3), <b>VistaIOoption</b>(3),</p>
 <h2>NOTES</h2>
<p><b>VistaIOParseFilterCmd</b> may modify the <i>argv</i> vector of command line arguments.</p> <h2>DIAGNOSTICS</h2>
<p><b>VistaIOParseFilterCmd</b> reports errors in command line options by printing directly to the standard error stream. For all major errors, <b>VistaIOParseFilterCmd</b> also exits the program with a status code of 1 rather than return to the caller. Error reports include the program name obtained from <i>argv</i>[0]. The following messages may be produced:</p>
<dl> 
<dt>``Duplicate -<i>option</i> option; ignoring all but last.''</dt> 
<dd>The specified option was found more than once on the command line.</dd> 
<dt>``Option -<i>option</i> has incorrect value <i>arg</i>.''</dt> 
<dd>One of the values associated with -<i>option</i> on the command line is <i>arg</i>, which is of the wrong form with respect to the type of value required.</dd> 
<dt>``Option -<i>option</i> requires <i>m</i> value(s); found only <i>n</i>.''</dt> 
<dd>The option keyword -<i>option</i> must be followed by <i>n</i> values on the command line. Only <i>m</i> were present, however.</dd> 
<dt>``Option -<i>option</i> must be specified.''</dt> 
<dd>The option -<i>option</i> is required but it was not present on the command line.</dd> 
<dt>``Unable to open input/output file <i>filename</i>.''</dt> 
<dd>An error was detected while attempting to open a file named on the command line.</dd>
</dl> <h2>AUTHOR</h2>
<p>David Lowe &lt;lowe@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
