---
title: "uselocale(3)"
name: "uselocale"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uselocale/"
description: "uselocale – set/get the locale for the calling thread"
---

<p>uselocale – set/get the locale for the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale.h&gt;
locale_t uselocale(locale_t newloc);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>uselocale():</p><pre><code>    Since glibc 2.10:
        _XOPEN_SOURCE &gt;= 700
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>uselocale</b>() function sets the current locale for the calling thread, and returns the thread's previously current locale. After a successful call to <b>uselocale</b>(), any calls by this thread to functions that depend on the locale will operate as though the locale has been set to <i>newloc</i>.</p>
<p>The <i>newloc</i> argument can have one of the following values:</p>
<dl> 
<dt>A handle returned by a call to</dt> 
<dd><b><a href="/docs/linux/man/3-newlocale/">newlocale</a></b>(3) or <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3) The calling thread's current locale is set to the specified locale.</dd> 
<dt>The special locale object handle</dt> 
<dd><b>LC_GLOBAL_LOCALE</b> The calling thread's current locale is set to the global locale determined by <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3).</dd> 
<dt><i>(locale_t) 0</i></dt> 
<dd>The calling thread's current locale is left unchanged (and the current locale is returned as the function result).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>uselocale</b>() returns the locale handle that was set by the previous call to <b>uselocale</b>() in this thread, or <b>LC_GLOBAL_LOCALE</b> if there was no such previous call. On error, it returns <i>(locale_t) 0</i>, and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>newloc</i> does not refer to a valid locale object.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.3. POSIX.1-2008.</p> <h2>NOTES</h2>
<p>Unlike <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b>uselocale</b>() does not allow selective replacement of individual locale categories. To employ a locale that differs in only a few categories from the current locale, use calls to <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3) and <b><a href="/docs/linux/man/3-newlocale/">newlocale</a></b>(3) to obtain a locale object equivalent to the current locale and modify the desired categories in that object.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-newlocale/">newlocale</a></b>(3) and <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3), <b><a href="/docs/linux/man/3-freelocale/">freelocale</a></b>(3), <b><a href="/docs/linux/man/3-newlocale/">newlocale</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>
