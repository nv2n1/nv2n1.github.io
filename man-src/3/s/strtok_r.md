---
title: "strtok_r(3)"
name: "strtok_r"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strtok_r/"
description: "strtok_r – string tokenize reentrant"
---

<p>strtok_r – string tokenize reentrant</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *strtok_r(char *_Nullable restrict str, const char *restrict delim,
               char **restrict saveptr);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>strtok_r():</p><pre><code>    _POSIX_C_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strtok_r</b>() function is a reentrant version of <b><a href="/docs/linux/man/3-strtok/">strtok</a></b>(3).</p>
<p>The <i>saveptr</i> argument is a pointer to a <i>char *</i> variable that is used internally by <b>strtok_r</b>() in order to maintain context between successive calls that parse the same string.</p>
<p>On the first call to <b>strtok_r</b>(), <i>str</i> should point to the string to be parsed, and the value of <i>*saveptr</i> is ignored (but see VERSIONS). In subsequent calls, <i>str</i> should be NULL, and <i>saveptr</i> (and the buffer that it points to) should be unchanged since the previous call.</p>
<p>Different strings may be parsed concurrently using sequences of calls to <b>strtok_r</b>() that specify different <i>saveptr</i> arguments.</p> <h2>RETURN VALUE</h2>
<p><b>strtok_r</b>() returns a pointer to the next token, or NULL if there are no more tokens.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strtok_r ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On some implementations, <i>*saveptr</i> is required to be NULL on the first call to <b>strtok_r</b>() that is being used to parse <i>str</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>The program below uses nested loops that employ <b>strtok_r</b>() to break a string into a two-level hierarchy of tokens. The first command-line argument specifies the string to be parsed. The second argument specifies the delimiter byte(s) to be used to separate that string into &quot;major&quot; tokens. The third argument specifies the delimiter byte(s) to be used to separate the &quot;major&quot; tokens into subtokens.</p>
<p>An example of the output produced by this program is the following:</p>

<pre>$<b> ./a.out 'a/bbb///cc;xxx:yyy:' ':;' '/'</b>
1: a/bbb///cc
         --&gt; a
         --&gt; bbb
         --&gt; cc
2: xxx
         --&gt; xxx
3: yyy
         --&gt; yyy
</pre><h3>Program source</h3>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
int
main(int argc, char *argv[])
{
    char *str1, *str2, *token, *subtoken;
    char *saveptr1, *saveptr2;
    int j;
    if (argc != 4) {
        fprintf(stderr, &quot;Usage: %s string delim subdelim\n&quot;,
                argv[0]);
        exit(EXIT_FAILURE);
    }
    for (j = 1, str1 = argv[1]; ; j++, str1 = NULL) {
        token = strtok_r(str1, argv[2], &amp;saveptr1);
        if (token == NULL)
            break;
        printf(&quot;%d: %s\n&quot;, j, token);
        for (str2 = token; ; str2 = NULL) {
            subtoken = strtok_r(str2, argv[3], &amp;saveptr2);
            if (subtoken == NULL)
                break;
            printf(&quot;\t --&gt; %s\n&quot;, subtoken);
        }
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strtok/">strtok</a></b>(3)</p>
