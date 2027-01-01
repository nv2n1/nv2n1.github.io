---
title: "pmprintf(3)"
name: "pmprintf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmprintf/"
description: "pmprintf, pmflush – print formatted output in a window or to standard error"
---

<p><b>pmprintf</b>, <b>pmflush</b> - print formatted output in a window or to standard error</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmprintf(const char *<i>fmt</i>, ... /*<i>args</i>*/); <br/> int pmflush(void);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The combination of <b>pmprintf</b> and <b>pmflush</b> produces output in either an <b>xconfirm</b>(1) window, on the standard error stream, or to a file in a manner similar to <b><a href="/docs/linux/man/3-fprintf/">fprintf</a></b>(3). The <i>fmt</i> argument is used to control the conversion, formatting, and printing of the variable length <i>args</i> list. The output technique is controlled via an environment variable.</p>
<p><b>pmprintf</b> appends the formatted message string to an internal buffer shared by the two routines, without actually producing any output.</p>
<p><b>pmflush</b> causes the internal buffer to be either displayed in a window, printed on standard error, or flushed to a file and the internal buffer to be cleared.</p> <h2>DIAGNOSTICS</h2>
<p>On successful completion, <b>pmprintf</b> returns the number of characters transmitted, while <b>pmflush</b> returns a value of zero on successful completion.</p>
<p>For either routine, a negative value is returned if an error was encountered, and this can be passed to <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3) to obtain the associated error message.</p> <h2>FILES</h2>
<p><b>pmprintf</b> uses the <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3) function to create a temporary file. This temporary file is deleted when <b>pmflush</b> is called.</p> <h2>ENVIRONMENT</h2>
<p>The environment variable <b>PCP_STDERR</b> controls the output technique used by <b>pmflush</b>:</p> <p>If <b>PCP_STDERR</b> is unset, the text is written onto the <i>stderr</i> stream of the caller.</p>
<p>If <b>PCP_STDERR</b> is set to the literal reserved word <b>DISPLAY</b> then the text will be displayed as a GUI dialog using <b>xconfirm</b>(1).</p>
<p>If <b>PCP_STDERR</b> is set to any other value then <b>pmflush</b> interprets the value as a file name and appends the text to that file. The file is created if it doesn't already exist, and in this case if the file creation fails, then <i>stderr</i> is used instead).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1), <b><a href="/docs/linux/man/3-fprintf/">fprintf</a></b>(3), <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3), <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3) and <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3).</p>
