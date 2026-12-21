---
title: "strsep(3)"
name: "strsep"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strsep/"
description: "strsep – string separate"
---

<p>strsep – string separate</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *strsep(char **restrict stringp, const char *restrict delim);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>strsep():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>If <i>*stringp</i> is NULL, the <b>strsep</b>() function returns NULL and does nothing else. Otherwise, this function finds the first token in the string <i>*stringp</i> that is delimited by one of the bytes in the string <i>delim</i>. This token is terminated by overwriting the delimiter with a null byte ('\0'), and <i>*stringp</i> is updated to point past the token. In case no delimiter was found, the token is taken to be the entire string <i>*stringp</i>, and <i>*stringp</i> is made NULL.</p> <h2>RETURN VALUE</h2>
<p>The <b>strsep</b>() function returns a pointer to the token, that is, it returns the original value of <i>*stringp</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strsep ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>4.4BSD.</p>
<p>The <b>strsep</b>() function was introduced as a replacement for <b><a href="/docs/linux/man/3-strtok/">strtok</a></b>(3), since the latter cannot handle empty fields.</p> <h2>CAVEATS</h2>
<p>Be cautious when using this function. If you do use it, note that:</p>
<dl> 
<dt>•</dt> 
<dd>The identity of the delimiting character is lost.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The program below is a port of the one found in <b><a href="/docs/linux/man/3-strtok/">strtok</a></b>(3), which, however, doesn't discard multiple delimiters or empty tokens:</p>

<pre>$<b> ./a.out 'a/bbb///cc;xxx:yyy:' ':;' '/'</b>
1: a/bbb///cc
         --&gt; a
         --&gt; bbb
         --&gt;
         --&gt;
         --&gt; cc
2: xxx
         --&gt; xxx
3: yyy
         --&gt; yyy
4:
         --&gt;
</pre><h3>Program source</h3>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
int
main(int argc, char *argv[])
{
    char *token, *subtoken;
    if (argc != 4) {
        fprintf(stderr, &quot;Usage: %s string delim subdelim\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    for (unsigned int j = 1; (token = strsep(&amp;argv[1], argv[2])); j++) {
        printf(&quot;%u: %s\n&quot;, j, token);
        while ((subtoken = strsep(&amp;token, argv[3])))
            printf(&quot;\t --&gt; %s\n&quot;, subtoken);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-string/">string</a></b>(3)</p>
