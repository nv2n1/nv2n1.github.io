---
title: "VistaIOIdentifyFiles(3)"
name: "vistaioidentifyfiles"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioidentifyfiles/"
description: "VistaIOIdentifyFiles – identify files specified by command line arguments"
---

<p>VistaIOIdentifyFiles – identify files specified by command line arguments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOBoolean VistaIOIdentifyFiles (noptions, options, keyword, argc, argv, fd)
int noptions;
VistaIOOptionDescRec options[noptions];
VistaIOStringConst keyword;
int *argc;
char *argv;
int fd;</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>noptions</i></dt> 
<dd>Specifies the number of entries in the table of option descriptors.</dd> 
<dt><i>options</i></dt> 
<dd>Specifies the location of the table of option descriptors.</dd> 
<dt><i>keyword</i></dt> 
<dd>Specifies the option keyword that is used on the command line to specify filenames.</dd> 
<dt><i>argc</i></dt> 
<dd>Specifies the number of command line arguments to be parsed, and returns the number of arguments that were not recognized as valid filenames.</dd> 
<dt><i>argv</i></dt> 
<dd>Specifies a vector of command line arguments to be parsed, and returns a vector of the arguments that were not recognized as valid filenames.</dd> 
<dt><i>fd</i></dt> 
<dd>May specify an open file descriptor that should be checked to ensure it corresponds to a file or pipe if no filenames are explicitly given by command line arguments. Or it may be -1 to indicate that no such checking should be done.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>By convention, a Vista program that reads one or more files can be told of those files in any of three ways:</p> <dl> 
<dt>(a)</dt> 
<dd>the filenames can be supplied as arguments to a command line option (e.g., <b>vxview -in</b> <i>file1 file2</i> ...);</dd> 
<dt>(b)</dt> 
<dd>the filenames can be supplied as command line arguments not associated with any particular option (e.g., <b>vxview</b> <i>file1 file2</i> ...); or</dd> 
<dt>(c)</dt> 
<dd>a file can be directed to the program's standard input stream (e.g., <b>vxview &lt;</b> <i>file1</i>).</dd>
</dl> <p>In parsing a command's arguments, these alternatives are considered in order. That is, first the program looks for an appropriate command line option (e.g., <b>-in</b>). If no such option has been specified, it checks for command line arguments not associated with any option. If those are also absent, it tries to read its file from the standard input stream.</p>
<p>Similarly, an output file may be specified using a command line option (e.g., <b>vconvolve -out</b> <i>file1</i>), or, by omitting the option and directing the program's standard output stream (e.g., <b>vconvolve &gt;</b> <i>file1</i>).</p>
<p><b>VistaIOIdentifyFiles</b> identifies a program's input files or output files according to this convention. It is called after <b>VistaIOParseCommand</b>(3) has parsed any command line arguments that can be identified as options, leaving the remaining arguments in <i>*argc</i> and <i>argv</i>. <b>VistaIOIdentifyFiles</b> is then called once to identify any input files, and perhaps again to identify an output file.</p>
<p>The <i>noptions</i> and <i>options</i> parameters specify the table used earlier by <b>VistaIOParseCommand</b> to parse command line options. (See <b>VistaIOoption</b>(3) for details.) The <i>argc</i> and <i>argv</i> parameters specify a list of command line arguments that <b>VistaIOParseCommand</b> has returned as unparsed (including the program's name, which should be first in this list). The <i>keyword</i> parameter specifies the command line option that may be used to specify filenames (e.g., ``in'' or ``out''), absent any ``-'' prefix. The entry in the option table for the option specified by <i>keyword</i> must (a) refer to a ``found'' flag that <b>VistaIOParseCommand</b> can use to record whether or not the option is present on the command line, and (b) refer to a location where the option's arguments can be stored.</p>
<p><b>VistaIOIdentifyFiles</b> consults the ``found'' flag to determine whether the option was present on the command line. If it was, <b>VistaIOIdentifyFiles</b> returns immediately. Otherwise, it then examines <i>*argc</i> to determine whether an appropriate number of unparsed command line arguments exist. If there are a sufficient number of arguments present, they are interpreted as filenames and stored at the location indicated by the option table entry</p>
<p>Finally, if no filenames are found either as arguments to a -<i>keyword</i> option or as additional command line arguments, <b>VistaIOIdentifyFiles</b> considers the possibility that a file has been attached to a file descriptor such as the standard input or output stream. You may wish to ensure that a file is allowed to default to one of these streams only if the stream has been associated with a file or pipe, and not a terminal. In that case, pass as <i>fd</i> the file descriptor that will serve as the default source or destination of the file, and <b>VistaIOIdentifyFiles</b> will check that it is indeed associated with a file or pipe. Otherwise, pass -1 for <i>fd</i> and it will not perform this check.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOIdentifyFiles</b> returns <small><b>TRUE</b></small> if it finds one or more files specified on the command line, and if the number of files specified is compatible with the <i>number</i> field of the option table entry. It returns <small><b>FALSE</b></small> if no files were specified, if the wrong number of files were specified, or if the file would default to a file descriptor but the file descriptor <i>fd</i> is not associated with a file or pipe.</p>
<p>On successful return <b>VistaIOIdentifyFiles</b> will have eliminated, from the list represented by <i>*argc</i> and <i>argv</i>, any command line arguments that it identified as filenames. Also, the filenames found will be stored at the location indicated by the option table entry for <i>keyword</i>. A default to the standard input or output stream will be identified by a filename of ``-''.</p> <h2>EXAMPLE</h2>
<p>The following fragment is drawn from a program that reads one or more files and writes a single file. The input files may be specified with a <b>-in</b> option, as extra command line arguments, or by being directed to the standard input stream. The output file may be specified with a <b>-out</b> option, and, if that option is not present, the file will be written to the standard output stream regardless of whether it is associated with a file or a terminal.</p>

<pre><b>VistaIOArgVector in_filenames;</b>
<b>VistaIOStringConst out_filename;</b>
<b>VistaIOBoolean in_found, out_found;</b>
<b>VistaIOOptionDescRec options[] = {</b>
<b>	{ &quot;in&quot;, VistaIOStringRepn, 0, &amp; in_filenames, &amp; in_found, </b>
<b>		NULL, &quot;Input file(s)&quot; },</b>
<b>	{ &quot;out&quot;, VistaIOStringRepn, 1, &amp; out_filename, &amp; out_found, </b>
<b>		NULL, &quot;Output file&quot; }</b>
<b>};</b>
<b>main (int argc, char *argv)</b>
<b>{</b>
<b>	/* Parse command line options: */</b>
<b>	if (! VistaIOParseCommand (VistaIONumber (options), options,</b>
<b>					&amp; argc, argv)) {</b>
<b>Usage:		VistaIOReportUsage (argv[0], VistaIONumber (options), options,</b>
<b>					&quot;file1 file2...&quot;);</b>
<b>		exit (1);</b>
<b>	}</b>
<b>	/* Identify input file(s): */</b>
<b>	if (! VistaIOIdentifyFiles (VistaIONumber (options), options, &quot;in&quot;,</b>
<b>					&amp; argc, argv, 0))</b>
<b>		goto Usage;</b>
<b>	/* Any remaining unparsed arguments are erroneous: */</b>
<b>	if (argc &gt; 1) {</b>
<b>		VistaIOReportBadArgs (argc, argv);</b>
<b>		goto Usage;</b>
<b>	}</b>
<b>	/* Identify output file: */</b>
<b>	if (! VistaIOIdentifyFiles (VistaIONumber (options), options, &quot;out&quot;,</b>
<b>					&amp; argc, argv, -1))</b>
<b>		goto Usage;</b>
<b>	/* Open and process each input file: */</b>
<b>	for (i = 0; i &lt; in_filenames.number; i++) {</b>
<b>		filename = ((VistaIOStringConst *) in_filename.vector)[i];</b>
<b>		if (strcmp (filename, &quot;-&quot;) != 0) {</b>
<b>			f = fopen (filename, &quot;r&quot;);</b>
<b>			if (f == NULL)</b>
<b>				VistaIOError (&quot;Unable to open file \&quot;%s\&quot;&quot;, filename);</b>
<b>		} else f = stdin;</b>
<b>		</b>...<b></b>
<b>	}</b>
<b>}</b>
</pre> <h2>SEE ALSO</h2>
<p><b>VistaIOOpenFile</b>(3), <b>VistaIOParseCommand</b>(3), <b>VistaIOReportBadArgs</b>(3), <b>VistaIOReportUsage</b>(3), <br/> <b>VistaIOoption</b>(3),</p>
 <h2>DIAGNOSTICS</h2>
<p><b>VistaIOIdentifyFiles</b> reports errors in command line options by printing directly to the standard error stream. Error reports include the program name obtained from <i>argv</i>[0]. The following messages may be produced:</p>
<dl> 
<dt>``<i>n</i> files must be specified by -<i>keyword</i> or extra command arguments''</dt> 
<dd>The program requires that <i>n</i> files be specified (<i>n</i> &gt; 1). Neither a -<i>keyword</i> option was present on the command line, nor were there at least <i>n</i> unparsed arguments that could be interpreted as filenames.</dd> 
<dt>``No file specified by -<i>keyword</i>, extra command argument, or &lt;''</dt> 
<dd>The program requires that at least one file be specified, and it can be specified in any of three ways. However, it wasn't specified in any form.</dd>
</dl>
<p>In addition, <b>VistaIOIdentifyFiles</b> may invoke <b>VistaIOError</b> with the following messages:</p>
<dl> 
<dt>``Option -<i>keyword</i> not defined in option table''</dt> 
<dd>The <i>keyword</i> parameter specified a keyword not defined in the option table.</dd> 
<dt>``No value storage for option -<i>keyword''</i></dt> 
<dd>The <i>keyword</i> parameter specifies an option table entry whose <i>value</i> field is <small><b>NULL</b></small></dd> 
<dt>``No &quot;found&quot; flag for option -<i>keyword''</i></dt> 
<dd>The <i>keyword</i> parameter specifies an option table entry whose <i>found</i> field doesn't point to a dedicated <b>VistaIOBoolean</b> variable.</dd> 
<dt>``Failed to fstat() fd <i>fd</i>''</dt> 
<dd>An <b>fstat</b>() call failed on the supplied file descriptor, <i>fd</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
