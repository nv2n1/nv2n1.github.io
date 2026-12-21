---

title: "getnetgrent_r(3)"
name: "getnetgrent_r"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getnetgrent_r/"
description: "setnetgrent, endnetgrent, getnetgrent, getnetgrent_r, innetgr – handle network group entries"
---

<p>setnetgrent, endnetgrent, getnetgrent, getnetgrent_r, innetgr – handle network group entries</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netdb.h&gt;
int setnetgrent(const char *netgroup);
void endnetgrent(void);
int getnetgrent(char **restrict host,
            char **restrict user, char **restrict domain);
int getnetgrent_r(size_t size;
            char **restrict host,
            char **restrict user, char **restrict domain,
            char buf[restrict size], size_t size);
int innetgr(const char *netgroup, const char *host,
            const char *user, const char *domain);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>setnetgrent(), endnetgrent(), getnetgrent(), getnetgrent_r(), innetgr():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <i>netgroup</i> is a SunOS invention. A netgroup database is a list of string triples (<i>hostname</i>, <i>username</i>, <i>domainname</i>) or other netgroup names. Any of the elements in a triple can be empty, which means that anything matches. The functions described here allow access to the netgroup databases. The file <i>/etc/nsswitch.conf</i> defines what database is searched.</p>
<p>The <b>setnetgrent</b>() call defines the netgroup that will be searched by subsequent <b>getnetgrent</b>() calls. The <b>getnetgrent</b>() function retrieves the next netgroup entry, and returns pointers in <i>host</i>, <i>user</i>, <i>domain</i>. A null pointer means that the corresponding entry matches any string. The pointers are valid only as long as there is no call to other netgroup-related functions. To avoid this problem you can use the GNU function <b>getnetgrent_r</b>() that stores the strings in the supplied buffer. To free all allocated buffers use <b>endnetgrent</b>().</p>
<p>In most cases you want to check only if the triplet (<i>hostname</i>, <i>username</i>, <i>domainname</i>) is a member of a netgroup. The function <b>innetgr</b>() can be used for this without calling the above three functions. Again, a null pointer is a wildcard and matches any string. The function is thread-safe.</p> <h2>RETURN VALUE</h2>
<p>These functions return 1 on success and 0 for failure.</p> <h2>FILES</h2>
<p><i>/etc/netgroup</i> <br/> <i>/etc/nsswitch.conf</i></p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>setnetgrent (), getnetgrent_r (), innetgr ()</td> <td>Thread safety</td> <td>MT-Unsafe race:netgrent locale</td> </tr> <tr> <td>endnetgrent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:netgrent</td> </tr> <tr> <td>getnetgrent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:netgrent race:netgrentbuf locale</td> </tr>
</table>
<p>In the above table, <i>netgrent</i> in <i>race:netgrent</i> signifies that if any of the functions <b>setnetgrent</b>(), <b>getnetgrent_r</b>(), <b>innetgr</b>(), <b>getnetgrent</b>(), or <b>endnetgrent</b>() are used in parallel in different threads of a program, then data races could occur.</p> <h2>VERSIONS</h2>
<p>In the BSD implementation, <b>setnetgrent</b>() returns void.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p><b>setnetgrent</b>(), <b>endnetgrent</b>(), <b>getnetgrent</b>(), and <b>innetgr</b>() are available on most UNIX systems. <b>getnetgrent_r</b>() is not widely available on other systems.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sethostent/">sethostent</a></b>(3), <b><a href="/docs/linux/man/3-setprotoent/">setprotoent</a></b>(3), <b><a href="/docs/linux/man/3-setservent/">setservent</a></b>(3)</p>
