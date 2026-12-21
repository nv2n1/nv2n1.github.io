---

title: "duplocale(3)"
name: "duplocale"
section: "3"
letter: "d"
url: "/docs/linux/man/3-duplocale/"
description: "duplocale – duplicate a locale object"
---

<p>duplocale – duplicate a locale object</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale.h&gt;
locale_t duplocale(locale_t locobj);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>duplocale():</p><pre><code>    Since glibc 2.10:
        _XOPEN_SOURCE &gt;= 700
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>duplocale</b>() function creates a duplicate of the locale object referred to by <i>locobj</i>.</p>
<p>If <i>locobj</i> is <b>LC_GLOBAL_LOCALE</b>, <b>duplocale</b>() creates a locale object containing a copy of the global locale determined by <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>duplocale</b>() returns a handle for the new locale object. On error, it returns <i>(locale_t) 0</i>, and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to create the duplicate locale object.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.3.</p> <h2>NOTES</h2>
<p>Duplicating a locale can serve the following purposes:</p>
<dl> 
<dt>•</dt> 
<dd>To create a copy of a locale object in which one of more categories are to be modified (using <b><a href="/docs/linux/man/3-newlocale/">newlocale</a></b>(3)).</dd> 
<dt>•</dt> 
<dd>To obtain a handle for the current locale which can used in other functions that employ a locale handle, such as <b><a href="/docs/linux/man/3-toupper_l/">toupper_l</a></b>(3). This is done by applying <b>duplocale</b>() to the value returned by the following call:</dd> 
 
<dd><pre>loc = uselocale((locale_t) 0);
    </pre> </dd> 
 
<dd>This technique is necessary, because the above <b><a href="/docs/linux/man/3-uselocale/">uselocale</a></b>(3) call may return the value <b>LC_GLOBAL_LOCALE</b>, which results in undefined behavior if passed to functions such as <b><a href="/docs/linux/man/3-toupper_l/">toupper_l</a></b>(3). Calling <b>duplocale</b>() can be used to ensure that the <b>LC_GLOBAL_LOCALE</b> value is converted into a usable locale object. See EXAMPLES, below.</dd>
</dl>
<p>Each locale object created by <b>duplocale</b>() should be deallocated using <b><a href="/docs/linux/man/3-freelocale/">freelocale</a></b>(3).</p> <h2>EXAMPLES</h2>
<p>The program below uses <b><a href="/docs/linux/man/3-uselocale/">uselocale</a></b>(3) and <b>duplocale</b>() to obtain a handle for the current locale which is then passed to <b><a href="/docs/linux/man/3-toupper_l/">toupper_l</a></b>(3). The program takes one command-line argument, a string of characters that is converted to uppercase and displayed on standard output. An example of its use is the following:</p>

<pre>$<b> ./a.out abc</b>;
ABC
</pre><h3>Program source</h3>

<pre>#define _XOPEN_SOURCE 700
#include &lt;ctype.h&gt;
#include &lt;err.h&gt;
#include &lt;locale.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    locale_t loc, nloc;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s string\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    /* This sequence is necessary, because uselocale() might return
       the value LC_GLOBAL_LOCALE, which can't be passed as an
       argument to toupper_l().  */
    loc = uselocale((locale_t) 0);
    if (loc == (locale_t) 0)
        err(EXIT_FAILURE, &quot;uselocale&quot;);
    nloc = duplocale(loc);
    if (nloc == (locale_t) 0)
        err(EXIT_FAILURE, &quot;duplocale&quot;);
    for (char *p = argv[1]; *p; p++)
        putchar(toupper_l(*p, nloc));
    printf(&quot;\n&quot;);
    freelocale(nloc);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-freelocale/">freelocale</a></b>(3), <b><a href="/docs/linux/man/3-newlocale/">newlocale</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-uselocale/">uselocale</a></b>(3), <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>
