---

title: "getnetbyaddr_r(3)"
name: "getnetbyaddr_r"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getnetbyaddr_r/"
description: "getnetent_r, getnetbyname_r, getnetbyaddr_r – get network entry (reentrant)"
---

<p>getnetent_r, getnetbyname_r, getnetbyaddr_r – get network entry (reentrant)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netdb.h&gt;
int getnetent_r(size_t size;
                struct netent *restrict result_buf,
                char buf[restrict size], size_t size,
                struct netent **restrict result,
                int *restrict h_errnop);
int getnetbyname_r(size_t size;
                const char *restrict name,
                struct netent *restrict result_buf,
                char buf[restrict size], size_t size,
                struct netent **restrict result,
                int *restrict h_errnop);
int getnetbyaddr_r(size_t size;
                uint32_t net, int type,
                struct netent *restrict result_buf,
                char buf[restrict size], size_t size,
                struct netent **restrict result,
                int *restrict h_errnop);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getnetent_r(), getnetbyname_r(), getnetbyaddr_r():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getnetent_r</b>(), <b>getnetbyname_r</b>(), and <b>getnetbyaddr_r</b>() functions are the reentrant equivalents of, respectively, <b><a href="/docs/linux/man/3-getnetent/">getnetent</a></b>(3), <b><a href="/docs/linux/man/3-getnetbyname/">getnetbyname</a></b>(3), and <b>getnetbynumber</b>(3). They differ in the way that the <i>netent</i> structure is returned, and in the function calling signature and return value. This manual page describes just the differences from the nonreentrant functions.</p>
<p>Instead of returning a pointer to a statically allocated <i>netent</i> structure as the function result, these functions copy the structure into the location pointed to by <i>result_buf</i>.</p>
<p>The <i>buf</i> array is used to store the string fields pointed to by the returned <i>netent</i> structure. (The nonreentrant functions allocate these strings in static storage.) The size of this array is specified in <i>size</i>. If <i>buf</i> is too small, the call fails with the error <b>ERANGE</b>, and the caller must try again with a larger buffer. (A buffer of size 1024 bytes should be sufficient for most applications.)</p>
<p>If the function call successfully obtains a network record, then <i>*result</i> is set pointing to <i>result_buf</i>; otherwise, <i>*result</i> is set to NULL.</p>
<p>The buffer pointed to by <i>h_errnop</i> is used to return the value that would be stored in the global variable <i>h_errno</i> by the nonreentrant versions of these functions.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0. On error, they return one of the positive error numbers listed in ERRORS.</p>
<p>On error, record not found (<b>getnetbyname_r</b>(), <b>getnetbyaddr_r</b>()), or end of input (<b>getnetent_r</b>()) <i>result</i> is set to NULL.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>(<b>getnetent_r</b>()) No more records in database.</dd> 
<dt><b>ERANGE</b></dt> 
<dd><i>buf</i> is too small. Try again with a larger buffer (and increased <i>size</i>).</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getnetent_r (), getnetbyname_r (), getnetbyaddr_r ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>Functions with similar names exist on some other systems, though typically with different calling signatures.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getnetent/">getnetent</a></b>(3), <b><a href="/docs/linux/man/5-networks/">networks</a></b>(5)</p>
