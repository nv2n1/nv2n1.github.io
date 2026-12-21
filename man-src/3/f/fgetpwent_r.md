---

title: "fgetpwent_r(3)"
name: "fgetpwent_r"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fgetpwent_r/"
description: "getpwent_r, fgetpwent_r – get passwd file entry reentrantly"
---

<p>getpwent_r, fgetpwent_r – get passwd file entry reentrantly</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pwd.h&gt;
int getpwent_r(size_t size;
               struct passwd *restrict pwbuf,
               char buf[restrict size], size_t size,
               struct passwd **restrict pwbufp);
int fgetpwent_r(size_t size;
               FILE *restrict stream, struct passwd *restrict pwbuf,
               char buf[restrict size], size_t size,
               struct passwd **restrict pwbufp);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getpwent_r(),</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><p>fgetpwent_r():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>getpwent_r</b>() and <b>fgetpwent_r</b>() are the reentrant versions of <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3) and <b><a href="/docs/linux/man/3-fgetpwent/">fgetpwent</a></b>(3). The former reads the next passwd entry from the stream initialized by <b><a href="/docs/linux/man/3-setpwent/">setpwent</a></b>(3). The latter reads the next passwd entry from <i>stream</i>.</p>
<p>The <i>passwd</i> structure is defined in <i>&lt;pwd.h&gt;</i> as follows:</p>

<pre>struct passwd {
    char    *pw_name;      /* username */
    char    *pw_passwd;    /* user password */
    uid_t    pw_uid;       /* user ID */
    gid_t    pw_gid;       /* group ID */
    char    *pw_gecos;     /* user information */
    char    *pw_dir;       /* home directory */
    char    *pw_shell;     /* shell program */
};
</pre><p>For more information about the fields of this structure, see <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5).</p>
<p>The nonreentrant functions return a pointer to static storage, where this static storage contains further pointers to user name, password, gecos field, home directory and shell. The reentrant functions described here return all of that in caller-provided buffers. First of all there is the buffer <i>pwbuf</i> that can hold a <i>struct passwd</i>. And next the buffer <i>buf</i> of size <i>size</i> that can hold additional strings. The result of these functions, the <i>struct passwd</i> read from the stream, is stored in the provided buffer <i>*pwbuf</i>, and a pointer to this <i>struct passwd</i> is returned in <i>*pwbufp</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 and <i>*pwbufp</i> is a pointer to the <i>struct passwd</i>. On error, these functions return an error value and <i>*pwbufp</i> is NULL.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>No more entries.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>Insufficient buffer space supplied. Try again with larger buffer.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getpwent_r ()</td> <td>Thread safety</td> <td>MT-Unsafe race:pwent locale</td> </tr> <tr> <td>fgetpwent_r ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
<p>In the above table, <i>pwent</i> in <i>race:pwent</i> signifies that if any of the functions <b>setpwent</b>(), <b>getpwent</b>(), <b>endpwent</b>(), or <b>getpwent_r</b>() are used in parallel in different threads of a program, then data races could occur.</p> <h2>VERSIONS</h2>
<p>Other systems use the prototype</p>

<pre>struct passwd *
getpwent_r(struct passwd *pwd, char buf[.size], int size);
</pre><p>or, better,</p>

<pre>int
getpwent_r(struct passwd *pwd, char buf[.size], int size,
           FILE **pw_fp);
</pre><h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>These functions are done in a style resembling the POSIX version of functions like <b><a href="/docs/linux/man/3-getpwnam_r/">getpwnam_r</a></b>(3).</p> <h2>NOTES</h2>
<p>The function <b>getpwent_r</b>() is not really reentrant since it shares the reading position in the stream with all other threads.</p> <h2>EXAMPLES</h2>
<pre>#define _GNU_SOURCE
#include &lt;pwd.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#define BUFLEN 4096
int
main(void)
{
    struct passwd pw;
    struct passwd *pwp;
    char buf[BUFLEN];
    int i;
    setpwent();
    for (;;) {
        i = getpwent_r(&amp;pw, buf, sizeof(buf), &amp;pwp);
        if (i)
            break;
        printf(&quot;%s (%jd)\tHOME %s\tSHELL %s\n&quot;, pwp-&gt;pw_name,
               (intmax_t) pwp-&gt;pw_uid, pwp-&gt;pw_dir, pwp-&gt;pw_shell);
    }
    endpwent();
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgetpwent/">fgetpwent</a></b>(3), <b><a href="/docs/linux/man/3-getpw/">getpw</a></b>(3), <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3), <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3), <b><a href="/docs/linux/man/3-getpwuid/">getpwuid</a></b>(3), <b><a href="/docs/linux/man/3-putpwent/">putpwent</a></b>(3), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)</p>
