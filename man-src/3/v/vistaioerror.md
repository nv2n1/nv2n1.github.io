---
title: "VistaIOError(3)"
name: "vistaioerror"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioerror/"
description: "VistaIOError, VistaIOSystemError – report a fatal error"
---

<p>VistaIOError, VistaIOSystemError – report a fatal error</p> <h2>SYNOPSIS</h2>
<pre><code>void VistaIOError (format [, arg...])
VistaIOStringConst format;
void VistaIOSystemError (format [, arg...])
VistaIOStringConst format;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>Specifies the format of the message that is to be reported.</dd> 
<dt><i>arg</i></dt> 
<dd>Specifies values that are to be included in the formatted message.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOError</b> is called to report a fatal error. It composes an error message and passes it to the fatal error handler, which typically prints the message and terminates the program (see <b>VistaIOSetErrorHandler</b>(3)).</p>
<p>The message composed by <b>VistaIOError</b> is of the form:</p>
 <pre><i>Program</i><b>: Fatal: </b><i>Description</i><b>.</b></pre> <p><i>Program</i>, the program's name, is included if it has been previously established with a call to <b>VistaIOSetProgramName</b>. <i>Description</i> is a string that has been formatted by <b>sprintf</b> using format, plus all of the optional arguments, <i>arg</i>.</p>
<p><b>VistaIOSystemError</b> is identical to <b>VistaIOError</b> except that it also includes in the message a phrase based on the current value of the external variable <b>errno</b>, which is used by system calls to return diagnostic codes. The message composed by <b>VistaIOSystemError</b> is of the form:</p>
 <pre><i>Program</i><b>: Fatal: </b><i>Description</i><b>: </b><i>Diagnostic</i><b>.</b></pre> <p><i>Diagnostic</i> is a short phrase corresponding to the value of <b>errno</b>. This phrase is drawn from the table used by <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3).</p> <h2>RETURN VALUES</h2>
<p>Neither <b>VistaIOError</b> nor <b>VistaIOSystemError</b> ever return.</p> <h2>EXAMPLES</h2>
<p>In this first example, the values of <b>attr_name</b>, <b>act_value</b>, and <b>exp_value</b> are incorporated into the error message produced by <b>VistaIOError</b>.</p>
 <pre><b>char *attr_name;</b>
<b>float act_value, exp_value;</b>
<b>if (act_value != exp_value)</b>
<b>	VistaIOError (&quot;MyRoutine: Attribute %s is %f rather than %f&quot;,</b>
<b>		attr_name, act_value, exp_value);</b></pre> <p>In this second example, the diagnostic phrase corresponding to the value of <b>errno</b> is incorporated into the error message produced by <b>VistaIOSystemError</b>.</p>
 <pre><b>if (ioctl (fd, request, arg) == -1)</b>
<b>	VistaIOSystemError (&quot;MyRoutine: ioctl failed&quot;);</b></pre> <h2>SEE ALSO</h2>
<p><b>VistaIOWarning</b>(3), <b>VistaIOSetErrorHandler</b>(3), <b>VistaIOSetProgramName</b>(3), , <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
