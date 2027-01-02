---
title: "VistaIOSetProgramName(3)"
name: "vistaiosetprogramname"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiosetprogramname/"
description: "VistaIOSetProgramName – register a program name for error messages"
---

<p>VistaIOSetProgramName – register a program name for error messages</p> <h2>SYNOPSIS</h2>
<pre><code>void VistaIOSetProgramName (name)
VistaIOStringConst name
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>Specifies the program's name as a null-terminated string, or is <small><b>NULL</b></small> to indicate that no program name should be registered.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOSetProgramName</b> determines what, if any, program name will be included in subsequent error messages composed by <b>VistaIOError</b> (3), <b>VistaIOSystemError</b>(3), <b>VistaIOWarning</b>(3), and <b>VistaIOSystemWarning</b>(3).</p>
<p>Initially, no program name is registered. If <b>VistaIOSetProgramName</b> is called with a string, that string is registered as the program name. If <b>VistaIOSetProgramName</b> is called with an argument of <small>NULL</small>, any previously-registered name is forgotten.</p> <h2>EXAMPLES</h2> <pre><b>int main (argc, argv)</b>
<b>int argc;</b>
<b>char *argv[];</b>
<b>{</b>
<b>	</b>...<b></b>
<b>	VistaIOSetProgramName (argv[0]);</b>
<b>	</b>...<b></b>
<b>}</b></pre> <h2>SEE ALSO</h2>
<p><b>VistaIOError</b>(3), <b>VistaIOWarning</b>(3), <b>VistaIOSetErrorHandler</b>(3), <b>VistaIOSetWarningHandler</b>(3),</p>
 <h2>NOTES</h2>
<p><b>VistaIOSetProgramName</b> does not make its own copy of the string it is passed. Consequently, storage used for the string must be maintained by the caller.</p> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
