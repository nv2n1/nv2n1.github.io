---
title: "strerror(3)"
name: "strerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strerror/"
description: "strerror, strerrorname_np, strerrordesc_np, strerror_r, strerror_l – string error-string"
---

<p>strerror, strerrorname_np, strerrordesc_np, strerror_r, strerror_l – string error-string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *strerror(int errnum);
const char *strerrorname_np(int errnum);
const char *strerrordesc_np(int errnum);
int strerror_r(size_t size;
               int errnum, char buf[size], size_t size);
               /* XSI-compliant */
char *strerror_r(size_t size;
               int errnum, char buf[size], size_t size);
               /* GNU-specific */
char *strerror_l(int errnum, locale_t locale);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>strerrorname_np(), strerrordesc_np():</p><pre><code>    _GNU_SOURCE</code></pre><p>strerror_r():</p><pre><code>    The XSI-compliant version is provided if:
        (_POSIX_C_SOURCE &gt;= 200112L) &amp;&amp; ! _GNU_SOURCE
    Otherwise, the GNU-specific version is provided.</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strerror</b>() function returns a pointer to a string that describes the error code passed in the argument <i>errnum</i>, possibly using the <b>LC_MESSAGES</b> part of the current locale to select the appropriate language. (For example, if <i>errnum</i> is <b>EINVAL</b>, the returned description will be &quot;Invalid argument&quot;.) This string must not be modified by the application, and the returned pointer will be invalidated on a subsequent call to <b>strerror</b>() or <b>strerror_l</b>(), or if the thread that obtained the string exits. No other library function, including <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3), will modify this string.</p>
<p>Like <b>strerror</b>(), the <b>strerrordesc_np</b>() function returns a pointer to a string that describes the error code passed in the argument <i>errnum</i>, with the difference that the returned string is not translated according to the current locale.</p>
<p>The <b>strerrorname_np</b>() function returns a pointer to a string containing the name of the error code passed in the argument <i>errnum</i>. For example, given <b>EPERM</b> as an argument, this function returns a pointer to the string &quot;EPERM&quot;. Given <b>0</b> as an argument, this function returns a pointer to the string &quot;0&quot;.</p> <h3>strerror_r()</h3>
<p><b>strerror_r</b>() is like <b>strerror</b>(), but might use the supplied buffer <i>buf</i> instead of allocating one internally. This function is available in two versions: an XSI-compliant version specified in POSIX.1-2001 (available since glibc 2.3.4, but not POSIX-compliant until glibc 2.13), and a GNU-specific version (available since glibc 2.0). The XSI-compliant version is provided with the feature test macros settings shown in the SYNOPSIS; otherwise the GNU-specific version is provided. If no feature test macros are explicitly defined, then (since glibc 2.4) <b>_POSIX_C_SOURCE</b> is defined by default with the value 200112L, so that the XSI-compliant version of <b>strerror_r</b>() is provided by default.</p>
<p>The XSI-compliant <b>strerror_r</b>() is preferred for portable applications. It returns the error string in the user-supplied buffer <i>buf</i> of size <i>size</i>.</p>
<p>The GNU-specific <b>strerror_r</b>() returns a pointer to a string containing the error message. This may be either a pointer to a string that the function stores in <i>buf</i>, or a pointer to some (immutable) static string (in which case <i>buf</i> is unused). If the function stores a string in <i>buf</i>, then at most <i>size</i> bytes are stored (the string may be truncated if <i>size</i> is too small and <i>errnum</i> is unknown). The string always includes a terminating null byte ('\0').</p> <h3>strerror_l()</h3>
<p><b>strerror_l</b>() is like <b>strerror</b>(), but maps <i>errnum</i> to a locale-dependent error message in the locale specified by <i>locale</i>. The behavior of <b>strerror_l</b>() is undefined if <i>locale</i> is the special locale object <b>LC_GLOBAL_LOCALE</b> or is not a valid locale object handle.</p> <h2>RETURN VALUE</h2>
<p>The <b>strerror</b>(), <b>strerror_l</b>(), and the GNU-specific <b>strerror_r</b>() functions return the appropriate error description string, or an &quot;Unknown error nnn&quot; message if the error number is unknown.</p>
<p>On success, <b>strerrorname_np</b>() and <b>strerrordesc_np</b>() return the appropriate error description string. If <i>errnum</i> is an invalid error number, these functions return NULL.</p>
<p>The XSI-compliant <b>strerror_r</b>() function returns 0 on success. On error, a (positive) error number is returned (since glibc 2.13), or -1 is returned and <i>errno</i> is set to indicate the error (before glibc 2.13).</p>
<p>POSIX.1-2001 and POSIX.1-2008 require that a successful call to <b>strerror</b>() or <b>strerror_l</b>() shall leave <i>errno</i> unchanged, and note that, since no function return value is reserved to indicate an error, an application that wishes to check for errors should initialize <i>errno</i> to zero before the call, and then check <i>errno</i> after the call.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>errnum</i> is not a valid error number.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>Insufficient storage was supplied to contain the error description string.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strerror ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>strerrorname_np (), strerrordesc_np ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>strerror_r (), strerror_l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
<p>Before glibc 2.32, <b>strerror</b>() is not MT-Safe.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>strerror</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd> 
<dt><b>strerror_r</b>()</dt> 
<dd></dd> 
<dt><b>strerror_l</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>strerrorname_np</b>()</dt> 
<dd></dd> 
<dt><b>strerrordesc_np</b>()</dt> 
<dd>GNU.</dd>
</dl>
<p>POSIX.1-2001 permits <b>strerror</b>() to set <i>errno</i> if the call encounters an error, but does not specify what value should be returned as the function result in the event of an error. On some systems, <b>strerror</b>() returns NULL if the error number is unknown. On other systems, <b>strerror</b>() returns a string something like &quot;Error nnn occurred&quot; and sets <i>errno</i> to <b>EINVAL</b> if the error number is unknown. C99 and POSIX.1-2008 require the return value to be non-NULL.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>strerror</b>()</dt> 
<dd>POSIX.1-2001, C89.</dd> 
<dt><b>strerror_r</b>()</dt> 
<dd>POSIX.1-2001.</dd> 
<dt><b>strerror_l</b>()</dt> 
<dd>glibc 2.6. POSIX.1-2008.</dd> 
<dt><b>strerrorname_np</b>()</dt> 
<dd></dd> 
<dt><b>strerrordesc_np</b>()</dt> 
<dd>glibc 2.32.</dd>
</dl> <h2>NOTES</h2>
<p><b>strerrorname_np</b>() and <b>strerrordesc_np</b>() are thread-safe and async-signal-safe.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-err/">err</a></b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/3-error/">error</a></b>(3), <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3), <b><a href="/docs/linux/man/3-strsignal/">strsignal</a></b>(3), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7), <b><a href="/docs/linux/man/7-signal-safety/">signal-safety</a></b>(7)</p>
