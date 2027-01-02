---
title: "VistaIOPrintParameters(3)"
name: "vistaioprintparameters"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioprintparameters/"
description: "VistaIOPrintParameters – print the values of a set of parameters"
---

<p>VistaIOPrintParameters – print the values of a set of parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
void VistaIOPrintParameters (FILE *f, int nparams, VistaIOOptionDescRec params[], VistaIOPointer values);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>f</i></dt> 
<dd>Specifies the stream to which the parameters are to be printed.</dd> 
<dt><i>nparams</i></dt> 
<dd>Specifies the number of entries in the table of option descriptors.</dd> 
<dt><i>params</i></dt> 
<dd>Specifies a table of option descriptors. Each entry describes one parameter.</dd> 
<dt><i>values</i></dt> 
<dd>Specifies the location of the structure containing the parameter values.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOPrintParameters</b> prints the names, descriptions, and values of a set of parameters.</p>
<p>The parameters are described by a table of option descriptors (see <b>VistaIOoption</b>(3)).</p>
<p>Parameter values must be stored in the structure pointed to by <i>values</i>. The offset at which a parameter lies within that structure must be supplied by the <i>value</i> field of the parameter's <i>params</i> table entry. Appropriate definitions having this property are produced by the <b>vpdc</b> compiler.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOoption</b>(3), <b>VistaIOLoadParameters</b>(3), <b>VistaIOParseParamOptions</b>(3), <b>VistaIOReportValidParamOptions</b>(3)</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
