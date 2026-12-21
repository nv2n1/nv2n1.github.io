---
title: "vwarnx(3)"
name: "vwarnx"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vwarnx/"
description: "err, verr, errx, verrx, warn, vwarn, warnx, vwarnx – formatted error messages"
---

<p>err, verr, errx, verrx, warn, vwarn, warnx, vwarnx – formatted error messages</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;err.h&gt;
[[noreturn]] void err(int eval, const char *fmt, ...);
[[noreturn]] void errx(int eval, const char *fmt, ...);
void warn(const char *fmt, ...);
void warnx(const char *fmt, ...);
#include &lt;stdarg.h&gt;
[[noreturn]] void verr(int eval, const char *fmt, va_list args);
[[noreturn]] void verrx(int eval, const char *fmt, va_list args);
void vwarn(const char *fmt, va_list args);
void vwarnx(const char *fmt, va_list args);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>err</b>() and <b>warn</b>() family of functions display a formatted error message on the standard error output. In all cases, the last component of the program name, a colon character, and a space are output. If the <i>fmt</i> argument is not NULL, the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)-like formatted error message is output. The output is terminated by a newline character.</p>
<p>The <b>err</b>(), <b>verr</b>(), <b>warn</b>(), and <b>vwarn</b>() functions append an error message obtained from <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3) based on the global variable <i>errno</i>, preceded by another colon and space unless the <i>fmt</i> argument is NULL.</p>
<p>The <b>errx</b>() and <b>warnx</b>() functions do not append an error message.</p>
<p>The <b>err</b>(), <b>verr</b>(), <b>errx</b>(), and <b>verrx</b>() functions do not return, but exit with the value of the argument <i>eval</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>err (), errx (), warn (), warnx (), verr (), verrx (), vwarn (), vwarnx ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>err</b>()</dt> 
 
<dt><b>warn</b>()</dt> 
<dd>4.4BSD.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Display the current <i>errno</i> information string and exit:</p>

<pre>p = malloc(size);
if (p == NULL)
    err(EXIT_FAILURE, NULL);
fd = open(file_name, O_RDONLY, 0);
if (fd == -1)
    err(EXIT_FAILURE, &quot;%s&quot;, file_name);
</pre><p>Display an error message and exit:</p>

<pre>if (tm.tm_hour &lt; START_TIME)
    errx(EXIT_FAILURE, &quot;too early, wait until %s&quot;,
            start_time_string);
</pre><p>Warn of an error:</p>

<pre>fd = open(raw_device, O_RDONLY, 0);
if (fd == -1)
    warnx(&quot;%s: %s: trying the block device&quot;,
            raw_device, strerror(errno));
fd = open(block_device, O_RDONLY, 0);
if (fd == -1)
    err(EXIT_FAILURE, &quot;%s&quot;, block_device);
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-error/">error</a></b>(3), <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3)</p>
