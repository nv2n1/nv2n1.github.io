---

title: "getservbyport_r(3)"
name: "getservbyport_r"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getservbyport_r/"
description: "getservent_r, getservbyname_r, getservbyport_r – get service entry (reentrant)"
---

<p>getservent_r, getservbyname_r, getservbyport_r – get service entry (reentrant)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netdb.h&gt;
int getservent_r(size_t size;
                 struct servent *restrict result_buf,
                 char buf[restrict size], size_t size,
                 struct servent **restrict result);
int getservbyname_r(size_t size;
                 const char *restrict name,
                 const char *restrict proto,
                 struct servent *restrict result_buf,
                 char buf[restrict size], size_t size,
                 struct servent **restrict result);
int getservbyport_r(size_t size;
                 int port,
                 const char *restrict proto,
                 struct servent *restrict result_buf,
                 char buf[restrict size], size_t size,
                 struct servent **restrict result);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getservent_r(), getservbyname_r(), getservbyport_r():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getservent_r</b>(), <b>getservbyname_r</b>(), and <b>getservbyport_r</b>() functions are the reentrant equivalents of, respectively, <b><a href="/docs/linux/man/3-getservent/">getservent</a></b>(3), <b><a href="/docs/linux/man/3-getservbyname/">getservbyname</a></b>(3), and <b><a href="/docs/linux/man/3-getservbyport/">getservbyport</a></b>(3). They differ in the way that the <i>servent</i> structure is returned, and in the function calling signature and return value. This manual page describes just the differences from the nonreentrant functions.</p>
<p>Instead of returning a pointer to a statically allocated <i>servent</i> structure as the function result, these functions copy the structure into the location pointed to by <i>result_buf</i>.</p>
<p>The <i>buf</i> array is used to store the string fields pointed to by the returned <i>servent</i> structure. (The nonreentrant functions allocate these strings in static storage.) The size of this array is specified in <i>size</i>. If <i>buf</i> is too small, the call fails with the error <b>ERANGE</b>, and the caller must try again with a larger buffer. (A buffer of size 1024 bytes should be sufficient for most applications.)</p>
<p>If the function call successfully obtains a service record, then <i>*result</i> is set pointing to <i>result_buf</i>; otherwise, <i>*result</i> is set to NULL.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0. On error, they return one of the positive error numbers listed in errors.</p>
<p>On error, record not found (<b>getservbyname_r</b>(), <b>getservbyport_r</b>()), or end of input (<b>getservent_r</b>()) <i>result</i> is set to NULL.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>(<b>getservent_r</b>()) No more records in database.</dd> 
<dt><b>ERANGE</b></dt> 
<dd><i>buf</i> is too small. Try again with a larger buffer (and increased <i>size</i>).</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getservent_r (), getservbyname_r (), getservbyport_r ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>Functions with similar names exist on some other systems, though typically with different calling signatures.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>EXAMPLES</h2>
<p>The program below uses <b>getservbyport_r</b>() to retrieve the service record for the port and protocol named in its first command-line argument. If a third (integer) command-line argument is supplied, it is used as the initial value for <i>size</i>; if <b>getservbyport_r</b>() fails with the error <b>ERANGE</b>, the program retries with larger buffer sizes. The following shell session shows a couple of sample runs:</p>

<pre>$<b> ./a.out 7 tcp 1</b>
ERANGE! Retrying with larger buffer
getservbyport_r() returned: 0 (success)  (size=87)
s_name=echo; s_proto=tcp; s_port=7; aliases=
$<b> ./a.out 77777 tcp</b>
getservbyport_r() returned: 0 (success)  (size=1024)
Call failed/record not found
</pre><h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;ctype.h&gt;
#include &lt;errno.h&gt;
#include &lt;netdb.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#define MAX_BUF 10000
#define streq(...)  (strcmp(__VA_ARGS__) == 0)
int
main(int argc, char *argv[])
{
    int size, erange_cnt, port, s;
    struct servent result_buf;
    struct servent *result;
    char buf[MAX_BUF];
    char *protop;
    if (argc &lt; 3) {
        printf(&quot;Usage: %s port-num proto-name [size]\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    port = htons(atoi(argv[1]));
    protop = (streq(argv[2], &quot;null&quot;) ||
              streq(argv[2], &quot;NULL&quot;)) ?  NULL : argv[2];
    size = 1024;
    if (argc &gt; 3)
        size = atoi(argv[3]);
    if (size &gt; MAX_BUF) {
        printf(&quot;Exceeded buffer limit (%d)\n&quot;, MAX_BUF);
        exit(EXIT_FAILURE);
    }
    erange_cnt = 0;
    do {
        s = getservbyport_r(port, protop, &amp;result_buf,
                            buf, size, &amp;result);
        if (s == ERANGE) {
            if (erange_cnt == 0)
                printf(&quot;ERANGE! Retrying with larger buffer\n&quot;);
            erange_cnt++;
            /* Increment a byte at a time so we can see exactly
               what size buffer was required.  */
            size++;
            if (size &gt; MAX_BUF) {
                printf(&quot;Exceeded buffer limit (%d)\n&quot;, MAX_BUF);
                exit(EXIT_FAILURE);
            }
        }
    } while (s == ERANGE);
    printf(&quot;getservbyport_r() returned: %s  (size=%d)\n&quot;,
           (s == 0) ? &quot;0 (success)&quot; : (s == ENOENT) ? &quot;ENOENT&quot; :
           strerror(s), size);
    if (s != 0 || result == NULL) {
        printf(&quot;Call failed/record not found\n&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;s_name=%s; s_proto=%s; s_port=%d; aliases=&quot;,
           result_buf.s_name, result_buf.s_proto,
           ntohs(result_buf.s_port));
    for (char **p = result_buf.s_aliases; *p != NULL; p++)
        printf(&quot;%s &quot;, *p);
    printf(&quot;\n&quot;);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getservent/">getservent</a></b>(3), <b><a href="/docs/linux/man/5-services/">services</a></b>(5)</p>
