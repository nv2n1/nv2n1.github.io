---
title: "VistaIOPrintOptions(3)"
name: "vistaioprintoptions"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioprintoptions/"
description: "VistaIOPrintOptions, VistaIOPrintOptionValue – print command line option settings"
---

<p>VistaIOPrintOptions, VistaIOPrintOptionValue – print command line option settings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
void VistaIOPrintOptions (FILE *f, int noptions, VistaIOOptionDescRec options[]);
int VistaIOPrintOptionValue (FILE *f, VistaIOOptionDescRec *option);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>f</i></dt> 
<dd>Specifies the stream on which to print.</dd> 
<dt><i>noptions</i></dt> 
<dd>Specifies the number of entries in the table of option descriptors.</dd> 
<dt><i>options</i></dt> 
<dd>Specifies a table of option descriptors. Each entry describes one command line option.</dd> 
<dt><i>option</i></dt> 
<dd>Specifies a single command line option whose value(s) are to be printed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOPrintOptions</b> prints the names, descriptions, and settings of a group of command line options.</p>
<p><b>VistaIOPrintOptionValue</b> prints the value or values of a single command line options.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOPrintOptionValue</b> returns the number of characters output.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOoption</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
