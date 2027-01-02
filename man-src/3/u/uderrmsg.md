---
title: "uderrmsg(3)"
name: "uderrmsg"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uderrmsg/"
description: "uderrmsg, uderrmode, uderrname, uderror, udadvise, udtime_stamp – Unidata error-messaging package"
---

<p>uderrmsg, uderrmode, uderrname, uderror, udadvise, udtime_stamp – Unidata error-messaging package</p> <h2>SYNOPSIS</h2>
<pre><code>#include "uderrmsg.h"
int	uderrmode(const int mode);
char*	uderrname(const char *name);
void	uderror(const char *fmt, ...);
void	udadvise(const char *fmt, ...);
char*	udtime_stamp(void);
#define	UD_FATAL
#define	UD_VERBOSE</code></pre><h2>DESCRIPTION</h2>
<p>These routines implement the Unidata error-messaging mechanism and should be used by all Unidata-conforming software.</p>
<p><b>uderrmode()</b> sets the mode of the error-messaging package and returns the previous mode. The mode is the bitwise or of zero or more of the following bit-set macro-constants. Setting a mode-bit enables the action and vice versa.</p>
 <dl> 
<dt><b>UD_FATAL</b></dt> 
<dd><b>uderror()</b> and <b>udadvise()</b> will abort the program after printing any error message.</dd> 
<dt><b>UD_VERBOSE</b></dt> 
<dd><b>uderror()</b> and <b>udadvise()</b> will print all messages.</dd>
</dl> <p>The default is <b>UD_FATAL | UD_VERBOSE</b>.</p>
<p><b>uderrname()</b> sets the program name to be used in all messages and returns the previous name. It should be called once at the beginning of each program using, for example, <b>argv[0]</b> for the argument. (the <b>udres</b>(3) function <b>udinit()</b> does this for you).</p>
<p><b>uderror()</b> prints a system error message on stderr if, and only if, the UD_VERBOSE mode-bit is set. This routine is used in place of <b><a href="/docs/linux/man/3-perror/">perror</a>(3)</b> and should be called when a system function returns an error status. The error message will consist of the program name, the error message supplied as arguments to <b>uderror()</b>, the system error message, and the system error number. The argument syntax is the same as for <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3). If the error-messaging package has the UD_FATAL mode-bit set, then this routine will abort after printing the message.</p>
<p>&quot;<b>errno</b>&quot; is cleared before returning.</p>
<p>If &quot;<b>stderr</b>&quot; is not a &quot;<b>tty</b>&quot;, then the error message will be prefixed by a time-stamp.</p>
<p><b>udadvise()</b> prints on stderr an error message consisting of <i>fmt</i> and any other arguments if, and only if, the UD_VERBOSE mode-bit is set. The syntax is the same as for <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3). If the error-messaging package has the UD_FATAL mode-bit set, then this routine will abort after printing the message.</p>
<p>If &quot;<b>stderr</b>&quot; is not a &quot;<b>tty</b>&quot;, then the error message will be prefixed by a time-stamp.</p>
<p><b>udtime_stamp()</b> returns a pointer to a static buffer containing a 0-terminated string of the current time in the Unidata-standard format.</p> <h2>EXAMPLE</h2>
<p>If &quot;<b>uderrname</b>&quot; has been called with argument &quot;<b>foobar</b>&quot;, then the following code</p>
 <pre>#include &quot;guise.h&quot;
#include &quot;uderrmsg.h&quot;
...
output()
{
	static char me[] = &quot;output&quot;; /* This routine's name */
...
uderrmode(UD_VERBOSE);
if (!allowed) {
	udadvise(&quot;%s: Writing to output file not allowed&quot;, me);
} else if (write(fd, buf, nbyte) == -1) {
	uderror(me);
	udadvise(&quot;%s: Couldn't write %d bytes to output file&quot;, me, nbyte);
} else {
...</pre> <p>will print the following error message if &quot;<b>allowed</b>&quot; is false:</p>

<p>foobar: output: Writing to output file not allowed</p>
<p>and might print the following error message if the <b><a href="/docs/linux/man/2-write/">write</a>(2)</b> fails:</p>
 <pre>foobar: output: no space left on device (errno=28)
foobar: output: Couldn't write 100000 bytes to output file</pre> <h2>SEE ALSO</h2>
<p><b>udres</b>(3), <b>udape</b>(3).</p>
