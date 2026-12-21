---

title: "mktemp(3)"
name: "mktemp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mktemp/"
description: "mktemp – make a unique temporary filename"
---

<p>mktemp – make a unique temporary filename</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
char *mktemp(char *template);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>mktemp():</p><pre><code>    Since glibc 2.12:
        (_XOPEN_SOURCE &gt;= 500) &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200112L)
            || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
            || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE
    Before glibc 2.12:
        _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p><i>Never use this function</i>; see BUGS.</p>
<p>The <b>mktemp</b>() function generates a unique temporary filename from <i>template</i>. The last six characters of <i>template</i> must be XXXXXX and these are replaced with a string that makes the filename unique. Since it will be modified, <i>template</i> must not be a string constant, but should be declared as a character array.</p> <h2>RETURN VALUE</h2>
<p>The <b>mktemp</b>() function always returns <i>template</i>. If a unique name was created, the last six bytes of <i>template</i> will have been modified in such a way that the resulting name is unique (i.e., does not exist already) If a unique name could not be created, <i>template</i> is made an empty string, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The last six characters of <i>template</i> were not XXXXXX.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mktemp ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD, POSIX.1-2001. Removed in POSIX.1-2008.</p> <h2>BUGS</h2>
<p>Never use <b>mktemp</b>(). Some implementations follow 4.3BSD and replace XXXXXX by the current process ID and a single letter, so that at most 26 different names can be returned. Since on the one hand the names are easy to guess, and on the other hand there is a race between testing whether the name exists and opening the file, every use of <b>mktemp</b>() is a security risk. The race is avoided by <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3) and <b><a href="/docs/linux/man/3-mkdtemp/">mkdtemp</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mktemp/">mktemp</a></b>(1), <b><a href="/docs/linux/man/3-mkdtemp/">mkdtemp</a></b>(3), <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3), <b><a href="/docs/linux/man/3-tempnam/">tempnam</a></b>(3), <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3), <b><a href="/docs/linux/man/3-tmpnam/">tmpnam</a></b>(3)</p>
