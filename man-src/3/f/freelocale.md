---

title: "freelocale(3)"
name: "freelocale"
section: "3"
letter: "f"
url: "/docs/linux/man/3-freelocale/"
description: "newlocale, freelocale – create, modify, and free a locale object"
---

<p>newlocale, freelocale – create, modify, and free a locale object</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale.h&gt;
locale_t newlocale(int category_mask, const char *locale,
                   locale_t base);
void freelocale(locale_t locobj);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>newlocale(), freelocale():</p><pre><code>    Since glibc 2.10:
        _XOPEN_SOURCE &gt;= 700
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>newlocale</b>() function creates a new locale object, or modifies an existing object, returning a reference to the new or modified object as the function result. Whether the call creates a new object or modifies an existing object is determined by the value of <i>base</i>:</p>
<dl> 
<dt>•</dt> 
<dd>If <i>base</i> is <i>(locale_t) 0</i>, a new object is created.</dd> 
<dt>•</dt> 
<dd>If <i>base</i> refers to valid existing locale object (i.e., an object returned by a previous call to <b>newlocale</b>() or <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3)), then that object is modified by the call. If the call is successful, the contents of <i>base</i> are unspecified (in particular, the object referred to by <i>base</i> may be freed, and a new object created). Therefore, the caller should ensure that it stops using <i>base</i> before the call to <b>newlocale</b>(), and should subsequently refer to the modified object via the reference returned as the function result. If the call fails, the contents of <i>base</i> remain valid and unchanged.</dd>
</dl>
<p>If <i>base</i> is the special locale object <b>LC_GLOBAL_LOCALE</b> (see <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3)), or is not <i>(locale_t) 0</i> and is not a valid locale object handle, the behavior is undefined.</p>
<p>The <i>category_mask</i> argument is a bit mask that specifies the locale categories that are to be set in a newly created locale object or modified in an existing object. The mask is constructed by a bitwise OR of the constants <b>LC_ADDRESS_MASK</b>, <b>LC_CTYPE_MASK</b>, <b>LC_COLLATE_MASK</b>, <b>LC_IDENTIFICATION_MASK</b>, <b>LC_MEASUREMENT_MASK</b>, <b>LC_MESSAGES_MASK</b>, <b>LC_MONETARY_MASK</b>, <b>LC_NUMERIC_MASK</b>, <b>LC_NAME_MASK</b>, <b>LC_PAPER_MASK</b>, <b>LC_TELEPHONE_MASK</b>, and <b>LC_TIME_MASK</b>. Alternatively, the mask can be specified as <b>LC_ALL_MASK</b>, which is equivalent to ORing all of the preceding constants.</p>
<p>For each category specified in <i>category_mask</i>, the locale data from <i>locale</i> will be used in the object returned by <b>newlocale</b>(). If a new locale object is being created, data for all categories not specified in <i>category_mask</i> is taken from the default (&quot;POSIX&quot;) locale.</p>
<p>The following preset values of <i>locale</i> are defined for all categories that can be specified in <i>category_mask</i>:</p>
<dl> 
<dt>&quot;POSIX&quot;</dt> 
<dd>A minimal locale environment for C language programs.</dd> 
<dt>&quot;C&quot;</dt> 
<dd>Equivalent to &quot;POSIX&quot;.</dd> 
<dt>&quot;&quot;</dt> 
<dd>An implementation-defined native environment corresponding to the values of the <b>LC_*</b> and <b>LANG</b> environment variables (see <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)).</dd>
</dl> <h3>freelocale()</h3>
<p>The <b>freelocale</b>() function deallocates the resources associated with <i>locobj</i>, a locale object previously returned by a call to <b>newlocale</b>() or <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3). If <i>locobj</i> is <b>LC_GLOBAL_LOCALE</b> or is not valid locale object handle, the results are undefined.</p>
<p>Once a locale object has been freed, the program should make no further use of it.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>newlocale</b>() returns a handle that can be used in calls to <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3), <b>freelocale</b>(), and other functions that take a <i>locale_t</i> argument. On error, <b>newlocale</b>() returns <i>(locale_t) 0</i>, and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>One or more bits in <i>category_mask</i> do not correspond to a valid locale category.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>locale</i> is NULL.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><i>locale</i> is not a string pointer referring to a valid locale.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to create a locale object.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.3.</p> <h2>NOTES</h2>
<p>Each locale object created by <b>newlocale</b>() should be deallocated using <b>freelocale</b>().</p> <h2>EXAMPLES</h2>
<p>The program below takes up to two command-line arguments, which each identify locales. The first argument is required, and is used to set the <b>LC_NUMERIC</b> category in a locale object created using <b>newlocale</b>(). The second command-line argument is optional; if it is present, it is used to set the <b>LC_TIME</b> category of the locale object.</p>
<p>Having created and initialized the locale object, the program then applies it using <b><a href="/docs/linux/man/3-uselocale/">uselocale</a></b>(3), and then tests the effect of the locale changes by:</p>
<dl> 
<dt>(1)</dt> 
<dd>Displaying a floating-point number with a fractional part. This output will be affected by the <b>LC_NUMERIC</b> setting. In many European-language locales, the fractional part of the number is separated from the integer part using a comma, rather than a period.</dd> 
<dt>(2)</dt> 
<dd>Displaying the date. The format and language of the output will be affected by the <b>LC_TIME</b> setting.</dd>
</dl>
<p>The following shell sessions show some example runs of this program.</p>
<p>Set the <b>LC_NUMERIC</b> category to <i>fr_FR</i> (French):</p>

<pre>$<b> ./a.out fr_FR</b>;
123456,789
Fri Mar  7 00:25:08 2014
</pre><p>Set the <b>LC_NUMERIC</b> category to <i>fr_FR</i> (French), and the <b>LC_TIME</b> category to <i>it_IT</i> (Italian):</p>

<pre>$<b> ./a.out fr_FR it_IT</b>;
123456,789
ven 07 mar 2014 00:26:01 CET
</pre><p>Specify the <b>LC_TIME</b> setting as an empty string, which causes the value to be taken from environment variable settings (which, here, specify <i>mi_NZ</i>, New Zealand Māori):</p>

<pre>$ LC_ALL=mi_NZ ./a.out fr_FR &quot;&quot;
123456,789
Te Paraire, te 07 o Poutū-te-rangi, 2014 00:38:44 CET
</pre><h3>Program source</h3>
<pre>#define _XOPEN_SOURCE 700
#include &lt;err.h&gt;
#include &lt;locale.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;time.h&gt;
int
main(int argc, char *argv[])
{
    char buf[100];
    time_t t;
    size_t s;
    struct tm *tm;
    locale_t loc, nloc;
    if (argc &lt; 2) {
        fprintf(stderr, &quot;Usage: %s locale1 [locale2]\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    /* Create a new locale object, taking the LC_NUMERIC settings
       from the locale specified in argv[1].  */
    loc = newlocale(LC_NUMERIC_MASK, argv[1], (locale_t) 0);
    if (loc == (locale_t) 0)
        err(EXIT_FAILURE, &quot;newlocale&quot;);
    /* If a second command-line argument was specified, modify the
       locale object to take the LC_TIME settings from the locale
       specified in argv[2].  We assign the result of this newlocale()
       call to 'nloc' rather than 'loc', since in some cases, we might
       want to preserve 'loc' if this call fails.  */
    if (argc &gt; 2) {
        nloc = newlocale(LC_TIME_MASK, argv[2], loc);
        if (nloc == (locale_t) 0)
            err(EXIT_FAILURE, &quot;newlocale&quot;);
        loc = nloc;
    }
    /* Apply the newly created locale to this thread.  */
    uselocale(loc);
    /* Test effect of LC_NUMERIC.  */
    printf(&quot;%8.3f\n&quot;, 123456.789);
    /* Test effect of LC_TIME.  */
    t = time(NULL);
    tm = localtime(&amp;t);
    if (tm == NULL)
        err(EXIT_FAILURE, &quot;time&quot;);
    s = strftime(buf, sizeof(buf), &quot;%c&quot;, tm);
    if (s == 0)
        err(EXIT_FAILURE, &quot;strftime&quot;);
    printf(&quot;%s\n&quot;, buf);
    /* Free the locale object.  */
    uselocale(LC_GLOBAL_LOCALE);    /* So 'loc' is no longer in use */
    freelocale(loc);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-uselocale/">uselocale</a></b>(3), <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>
