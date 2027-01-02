---
title: "VistaIOSetErrorHandler(3)"
name: "vistaioseterrorhandler"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioseterrorhandler/"
description: "VistaIOSetErrorHandler – register a procedure to be called on any fatal error"
---

<p>VistaIOSetErrorHandler – register a procedure to be called on any fatal error</p> <h2>SYNOPSIS</h2>
<pre><code>void VistaIOSetErrorHandler (VistaIOErrorHandler *handler);
typedef void VistaIOErrorHandler (VistaIOStringConst message);
void VistaIODefaultError (VistaIOStringConst message);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>handler</i></dt> 
<dd>Specifies the new fatal error handler.</dd> 
<dt><i>message</i></dt> 
<dd>Specifies a null-terminated error message string to be reported.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOSetErrorHandler</b> registers a procedure, <i>handler</i>, as the fatal error handler. That procedure is called by <b>VistaIOError</b>(3) or by <b>VistaIOSystemError</b>(3) to report any fatal error. When called, it is passed a string, <i>message</i>, containing a textual description of the error.</p>
<p>Only one procedure serves as the fatal error handler at any one time.</p>
<p>Prior to the first call to <b>VistaIOSetErrorHandler</b>, the procedure <b>VistaIODefaultError</b> is the fatal error handler. This procedure will write the error message to the standard error stream, then terminate the program by calling <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) with a status value of 1. <b>VistaIODefaultError</b> can be re-established as the fatal error handler at any time by calling <b>VistaIOSetErrorHandler</b> with a <small><b>NULL</b></small> argument.</p> <h2>RETURN VALUES</h2>
<p>A fatal error handler should never return.</p> <h2>EXAMPLES</h2>
<p>To adopt an error handler that writes messages both to the standard error stream and to a log file, one might do the following:</p> 
<pre><b>FILE *log_file;</b>
<b>void MyErrorHandler (message)</b>
<b>	VistaIOStringConst message;</b>
<b>{</b>
<b>	fputs (message, stderr);</b>
<b>	fputs (message, log_file);</b>
<b>	exit (1);</b>
<b>}</b>
<b>int main (</b>...<b>)</b>
<b>{</b>
<b>	</b>...<b></b>
<b>	log_file = fopen (&quot;log&quot;, &quot;w&quot;);</b>
<b>	VistaIOSetErrorHandler (MyErrorHandler);</b>
<b>	</b>...<b></b>
<b>}</b></pre> <h2>SEE ALSO</h2>
<p><b>VistaIOError</b>(3), <b>VistaIOSetWarningHandler</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
