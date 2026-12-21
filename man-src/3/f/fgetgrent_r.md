---

title: "fgetgrent_r(3)"
name: "fgetgrent_r"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fgetgrent_r/"
description: "getgrent_r, fgetgrent_r – get group file entry reentrantly"
---

<p>getgrent_r, fgetgrent_r – get group file entry reentrantly</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;grp.h&gt;
int getgrent_r(size_t size;
               struct group *restrict gbuf,
               char buf[restrict size], size_t size,
               struct group **restrict gbufp);
int fgetgrent_r(size_t size;
               FILE *restrict stream, struct group *restrict gbuf,
               char buf[restrict size], size_t size,
               struct group **restrict gbufp);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getgrent_r():</p><pre><code>    _GNU_SOURCE</code></pre><p>fgetgrent_r():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>getgrent_r</b>() and <b>fgetgrent_r</b>() are the reentrant versions of <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3) and <b><a href="/docs/linux/man/3-fgetgrent/">fgetgrent</a></b>(3). The former reads the next group entry from the stream initialized by <b><a href="/docs/linux/man/3-setgrent/">setgrent</a></b>(3). The latter reads the next group entry from <i>stream</i>.</p>
<p>The <i>group</i> structure is defined in <i>&lt;grp.h&gt;</i> as follows:</p>

<pre>struct group {
    char   *gr_name;        /* group name */
    char   *gr_passwd;      /* group password */
    gid_t   gr_gid;         /* group ID */
    char  **gr_mem;         /* NULL-terminated array of pointers
                               to names of group members */
};
</pre><p>For more information about the fields of this structure, see <b><a href="/docs/linux/man/5-group/">group</a></b>(5).</p>
<p>The nonreentrant functions return a pointer to static storage, where this static storage contains further pointers to group name, password, and members. The reentrant functions described here return all of that in caller-provided buffers. First of all there is the buffer <i>gbuf</i> that can hold a <i>struct group</i>. And next the buffer <i>buf</i> of size <i>size</i> that can hold additional strings. The result of these functions, the <i>struct group</i> read from the stream, is stored in the provided buffer <i>*gbuf</i>, and a pointer to this <i>struct group</i> is returned in <i>*gbufp</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 and <i>*gbufp</i> is a pointer to the <i>struct group</i>. On error, these functions return an error value and <i>*gbufp</i> is NULL.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>No more entries.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>Insufficient buffer space supplied. Try again with larger buffer.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getgrent_r ()</td> <td>Thread safety</td> <td>MT-Unsafe race:grent locale</td> </tr> <tr> <td>fgetgrent_r ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
<p>In the above table, <i>grent</i> in <i>race:grent</i> signifies that if any of the functions <b><a href="/docs/linux/man/3-setgrent/">setgrent</a></b>(3), <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3), <b><a href="/docs/linux/man/3-endgrent/">endgrent</a></b>(3), or <b>getgrent_r</b>() are used in parallel in different threads of a program, then data races could occur.</p> <h2>VERSIONS</h2>
<p>Other systems use the prototype</p>

<pre>struct group *getgrent_r(struct group *grp, char buf[.size],
                         int size);
</pre><p>or, better,</p>

<pre>int getgrent_r(struct group *grp, char buf[.size], int size,
               FILE **gr_fp);
</pre><h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>These functions are done in a style resembling the POSIX version of functions like <b><a href="/docs/linux/man/3-getpwnam_r/">getpwnam_r</a></b>(3).</p> <h2>NOTES</h2>
<p>The function <b>getgrent_r</b>() is not really reentrant since it shares the reading position in the stream with all other threads.</p> <h2>EXAMPLES</h2>
<pre>#define _GNU_SOURCE
#include &lt;grp.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#define BUFLEN 4096
int
main(void)
{
    struct group grp;
    struct group *grpp;
    char buf[BUFLEN];
    int i;
    setgrent();
    for (;;) {
        i = getgrent_r(&amp;grp, buf, sizeof(buf), &amp;grpp);
        if (i)
            break;
        printf(&quot;%s (%jd):&quot;, grpp-&gt;gr_name, (intmax_t) grpp-&gt;gr_gid);
        for (size_t j = 0; ; j++) {
            if (grpp-&gt;gr_mem[j] == NULL)
                break;
            printf(&quot; %s&quot;, grpp-&gt;gr_mem[j]);
        }
        printf(&quot;\n&quot;);
    }
    endgrent();
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgetgrent/">fgetgrent</a></b>(3), <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3), <b><a href="/docs/linux/man/3-getgrgid/">getgrgid</a></b>(3), <b><a href="/docs/linux/man/3-getgrnam/">getgrnam</a></b>(3), <b><a href="/docs/linux/man/3-putgrent/">putgrent</a></b>(3), <b><a href="/docs/linux/man/5-group/">group</a></b>(5)</p>
