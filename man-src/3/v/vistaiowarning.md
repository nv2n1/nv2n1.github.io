---
title: "VistaIOWarning(3)"
name: "vistaiowarning"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiowarning/"
description: "VistaIOWarning, VistaIOSystemWarning – report a nonfatal error"
---

<p>VistaIOWarning, VistaIOSystemWarning – report a nonfatal error</p> <h2>SYNOPSIS</h2>
<pre><code>void VistaIOWarning (format [, arg...])
VistaIOStringConst format;
void VistaIOSystemWarning (format [, arg...])
VistaIOStringConst format;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>Specifies the format of the message that is to be reported.</dd> 
<dt><i>arg</i></dt> 
<dd>Specifies values that are to be included in the formatted message.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOWarning</b> is called to report a nonfatal error. It composes an error message and passes it to the nonfatal error handler, which typically prints the message and returns (see <b>VistaIOSetWarningHandler</b>(3)).</p>
<p>The message composed by <b>VistaIOWarning</b> is of the form:</p>
 <pre><i>Program</i><b>: Warning: </b><i>Description</i><b>.</b></pre> <p><i>Program</i>, the program's name, is included if it has been previously established with a call to <b>VistaIOSetProgramName</b>. <i>Description</i> is a string that has been formatted by <b>sprintf</b> using <i>format</i>, plus all of the optional arguments, <i>arg</i>.</p>
<p><b>VistaIOSystemWarning</b> is identical to <b>VistaIOWarning</b> except that it also includes in the message a phrase based on the current value of the external variable <b>errno</b>, which is used by system calls to return diagnostic codes. The message composed by <b>VistaIOSystemWarning</b> is of the form:</p>
 <pre><i>Program</i><b>: Warning: </b><i>Description</i><b>: </b><i>Diagnostic</i><b>.</b></pre> <p><i>Diagnostic</i> is a short phrase corresponding to the value of <b>errno</b>. This phrase is drawn from the table used by <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3).</p> <h2>EXAMPLES</h2>
<p>In this first example, the values of <b>attr_name</b>, <b>act_value</b>, and <b>exp_value</b> are incorporated into the error message produced by <b>VistaIOWarning</b>.</p>
 <pre><b>char *attr_name;</b>
<b>float act_value, exp_value;</b>
<b>if (act_value != exp_value)</b>
<b>	VistaIOWarning (&quot;MyRoutine: Attribute %s is %f rather than %f&quot;,</b>
<b>		attr_name, act_value, exp_value);</b></pre> <p>In this second example, the diagnostic phrase corresponding to the value of <b>errno</b> is incorporated into the error message produced by <b>VistaIOSystemWarning</b>.</p>
 <pre><b>if (ioctl (fd, request, arg) == -1)</b>
<b>	VistaIOSystemWarning (&quot;MyRoutine: ioctl failed&quot;);</b></pre> <h2>SEE ALSO</h2>
<p><b>VistaIOError</b>(3), <b>VistaIOSetWarningHandler</b>(3), <b>VistaIOSetProgramName</b>(3), <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
