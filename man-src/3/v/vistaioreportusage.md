---
title: "VistaIOReportUsage(3)"
name: "vistaioreportusage"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioreportusage/"
description: "VistaIOReportUsage, VistaIOReportValidOptions – report valid command line arguments"
---

<p>VistaIOReportUsage, VistaIOReportValidOptions – report valid command line arguments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
void VistaIOReportUsage (program, noptions, options, other_args)
VistaIOStringConst program, other_args;
int noptions;
VistaIOOptionDescRec options[noptions];
void VistaIOReportValidOptions (noptions, options)
int noptions;
VistaIOOptionDescRec options[noptions];
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>program</i></dt> 
<dd>Specifies the program's name. Usually <b>argv[0]</b> is passed.</dd> 
<dt><i>noptions</i></dt> 
<dd>Specifies the number of entries in the table of option descriptors.</dd> 
<dt><i>options</i></dt> 
<dd>Specifies the location of the table of option descriptors.</dd> 
<dt><i>other_args</i></dt> 
<dd>May specify a string describing any options the program accepts other than those described in the options table, or it may be <small><b>NULL</b></small></dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOReportUsage</b> prints, to the standard error stream, information about how to use a program. It first prints a line of the form:</p>

<p><b>Usage: </b><i>program</i><b> &lt;options&gt; </b><i>other_args</i><b>, where &lt;options&gt; includes:</b></p>
<p>The <i>program</i> argument supplies the <i>program</i> component of this line, and the <i>other_args</i> argument supplies the <i>other_args</i> component. If the program accepts no options other than those described in the options table, <i>other_args</i> should be <small><b>NULL</b></small>.</p>
<p><b>VistaIOReportUsage</b> then calls <b>VistaIOReportValidOptions</b> to print a summary of the options described by <i>noptions</i> and <i>options</i>.</p>
<p><b>VistaIOReportValidOptions</b> prints a description of each option in a table of option descriptors. The description is intended to advise a program user. It indicates what keyword signals the option's presence in the command line, whether it is optional, how many values must follow it, what type those values should have, what keywords may be used as values for the option, and what default value(s) the option has. The description will also include any ``blurb'' string of help information that is found in the option's table entry. The information is printed to the standard error stream.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOParseCommand</b>(3), <b>VistaIOReportBadArgs</b>(3), <b>VistaIOoption</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
