---
title: "VistaIOSetWarningHandler(3)"
name: "vistaiosetwarninghandler"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiosetwarninghandler/"
description: "VistaIOSetWarningHandler – register a procedure to be called on any nonfatal error"
---

<p>VistaIOSetWarningHandler – register a procedure to be called on any nonfatal error</p> <h2>SYNOPSIS</h2>
<pre><code>void VistaIOSetWarningHandler (VistaIOWarningHandler *handler)
typedef void VistaIOWarningHandler (VistaIOStringConst message);
void VistaIODefaultWarning (VistaIOStringConst message);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>handler</i></dt> 
<dd>Specifies the new nonfatal error handler.</dd> 
<dt><i>message</i></dt> 
<dd>Specifies a null-terminated error message string to be reported.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOSetWarningHandler</b> registers a procedure, <i>handler</i>, as the nonfatal error handler. That procedure is called by <b>VistaIOWarning</b>(3) or by <b>VistaIOSystemWarning</b>(3) to report any nonfatal error. When called it is passed a string, <i>message</i>, containing a textual description of the error.</p>
<p>Only one procedure serves as the nonfatal error handler at any one time.</p>
<p>Prior to the first call to <b>VistaIOSetWarningHandler</b>, the procedure <b>VistaIODefaultWarning</b> is the nonfatal error handler. This procedure will write the error message to the standard error stream, then return. <b>VistaIODefaultWarning</b> can be re-established as the fatal error handler at any time by calling <b>VistaIOSetWarningHandler</b> with a <small><b>NULL</b></small> argument.</p> <h2>EXAMPLES</h2>
<p>To adopt a warning handler that writes messages both to the standard error stream and to a log file, one might do the following:</p> 
<pre><b>FILE *log_file;</b>
<b>void MyWarningHandler (message)</b>
<b>	VistaIOStringConst message;</b>
<b>{</b>
<b>	fputs (message, stderr);</b>
<b>	fputs (message, log_file);</b>
<b>}</b>
<b>int main (</b>...<b>)</b>
<b>{</b>
<b>	</b>...<b></b>
<b>	log_file = fopen (&quot;log&quot;, &quot;w&quot;);</b>
<b>	VistaIOSetWarningHandler (MyWarningHandler);</b>
<b>	</b>...<b></b>
<b>}</b></pre> <h2>SEE ALSO</h2>
<p><b>VistaIOWarning</b>(3), <b>VistaIOSetErrorHandler</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
