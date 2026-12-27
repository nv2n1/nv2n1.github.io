---
title: "vwarnc(3)"
name: "vwarnc"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vwarnc/"
description: "errc, verrc, warnc, vwarnc – formatted error messages"
---

<p><code>errc</code>, <code>verrc</code>, <code>warnc</code>, <code>vwarnc</code> – formatted error messages</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;err.h&gt; (See libbsd(7) for include usage.)
void
errc(int status, int code, const char *fmt, ...);
void
verrc(int status, int code, const char *fmt, va_list args);
void
warnc(int code, const char *fmt, ...);
void
vwarnc(int code, const char *fmt, va_list args);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>err</code>() and <code>warn</code>() family of functions display a formatted error message on the standard error output. In all cases, the last component of the program name, followed by a colon (‘:’) character and a space, are output. The text that follows depends on the function being called. The <var>fmt</var> specification (and associated arguments) may be any format allowed by <a href="/docs/linux/man/3-printf/">printf</a>(3) or <code>NULL</code>. If the <var>fmt</var> argument is not <code>NULL</code>, the formatted error message is output.</p>
<p>The functions all output an error message string affiliated with an error value (see <a href="/docs/linux/man/3-strerror/">strerror</a>(3)), preceded by a colon character and a space if <var>fmt</var> is not <code>NULL</code>. That is, the output is as follows:</p> <pre>progname: fmt: error message string</pre> <p>if <var>fmt</var> is not <code>NULL</code>, or:</p> <pre>progname: error message string</pre> <p>if it is.</p>
<p>The argument <var>code</var> is used as the error value instead of the current value of the global variable <var>errno</var>.</p>
<p>In all cases, the output is followed by a newline character.</p>
<p>The <code>errc</code>(), and <code>verrc</code>() functions do not return, but exit with the value of the argument <var>status</var>.</p> <h2>EXAMPLES</h2>
<p>Display the current <var>errno</var> information string and exit:</p> <pre>if ((p = malloc(size)) == NULL)
	err(1, NULL);
if ((fd = open(file_name, O_RDONLY, 0)) == -1)
	err(1, &quot;%s&quot;, file_name);</pre> <p>Display an error message and exit:</p> <pre>if (tm.tm_hour &lt; START_TIME)
	errx(1, &quot;too early, wait until %s&quot;, start_time_string);</pre> <p>Warn of an error:</p> <pre>if ((fd = open(raw_device, O_RDONLY, 0)) == -1)
	warnx(&quot;%s: %s: trying the block device&quot;,
	    raw_device, strerror(errno));
if ((fd = open(block_device, O_RDONLY, 0)) == -1)
	err(1, &quot;%s&quot;, block_device);</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-err/">err</a>(3) <a href="/docs/linux/man/3-exit/">exit</a>(3), <a href="/docs/linux/man/3-perror/">perror</a>(3), <a href="/docs/linux/man/3-printf/">printf</a>(3), <a href="/docs/linux/man/3-strerror/">strerror</a>(3)</p> <h2>HISTORY</h2>
<p>The functions <code>errc</code>(), <code>verrc</code>(), <code>warnc</code>(), and <code>vwarnc</code>() first appeared in FreeBSD 3.0, NetBSD 7.0 and OpenBSD 5.6.</p> <h2>CAVEATS</h2>
<p>It is important never to pass a string with user-supplied data as a format without using ‘<code>%s</code>’. An attacker can put format specifiers in the string to mangle the stack, leading to a possible security hole. This holds true even if the string has been built “by hand” using a function like <code>snprintf</code>(), as the resulting string may still contain user-supplied conversion specifiers for later interpolation by the <code>err</code>() and <code>warn</code>() family of functions.</p>
<p>Always be sure to use the proper secure idiom:</p> <pre>errc(1, 0, &quot;%s&quot;, string);</pre>
