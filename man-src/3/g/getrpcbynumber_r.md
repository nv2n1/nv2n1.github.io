---

title: "getrpcbynumber_r(3)"
name: "getrpcbynumber_r"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getrpcbynumber_r/"
description: "getrpcent_r, getrpcbyname_r, getrpcbynumber_r – get RPC entry (reentrant)"
---

<p>getrpcent_r, getrpcbyname_r, getrpcbynumber_r – get RPC entry (reentrant)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netdb.h&gt;
int getrpcent_r(size_t size;
                struct rpcent *result_buf, char buf[size],
                size_t size, struct rpcent **result);
int getrpcbyname_r(size_t size;
                const char *name,
                struct rpcent *result_buf, char buf[size],
                size_t size, struct rpcent **result);
int getrpcbynumber_r(size_t size;
                int number,
                struct rpcent *result_buf, char buf[size],
                size_t size, struct rpcent **result);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getrpcent_r(), getrpcbyname_r(), getrpcbynumber_r():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getrpcent_r</b>(), <b>getrpcbyname_r</b>(), and <b>getrpcbynumber_r</b>() functions are the reentrant equivalents of, respectively, <b><a href="/docs/linux/man/3-getrpcent/">getrpcent</a></b>(3), <b><a href="/docs/linux/man/3-getrpcbyname/">getrpcbyname</a></b>(3), and <b><a href="/docs/linux/man/3-getrpcbynumber/">getrpcbynumber</a></b>(3). They differ in the way that the <i>rpcent</i> structure is returned, and in the function calling signature and return value. This manual page describes just the differences from the nonreentrant functions.</p>
<p>Instead of returning a pointer to a statically allocated <i>rpcent</i> structure as the function result, these functions copy the structure into the location pointed to by <i>result_buf</i>.</p>
<p>The <i>buf</i> array is used to store the string fields pointed to by the returned <i>rpcent</i> structure. (The nonreentrant functions allocate these strings in static storage.) The size of this array is specified in <i>size</i>. If <i>buf</i> is too small, the call fails with the error <b>ERANGE</b>, and the caller must try again with a larger buffer. (A buffer of size 1024 bytes should be sufficient for most applications.)</p>
<p>If the function call successfully obtains an RPC record, then <i>*result</i> is set pointing to <i>result_buf</i>; otherwise, <i>*result</i> is set to NULL.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0. On error, they return one of the positive error numbers listed in ERRORS.</p>
<p>On error, record not found (<b>getrpcbyname_r</b>(), <b>getrpcbynumber_r</b>()), or end of input (<b>getrpcent_r</b>()) <i>*result</i> is set to NULL.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>(<b>getrpcent_r</b>()) No more records in database.</dd> 
<dt><b>ERANGE</b></dt> 
<dd><i>buf</i> is too small. Try again with a larger buffer (and increased <i>size</i>).</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getrpcent_r (), getrpcbyname_r (), getrpcbynumber_r ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>Functions with similar names exist on some other systems, though typically with different calling signatures.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getrpcent/">getrpcent</a></b>(3), <b><a href="/docs/linux/man/5-rpc/">rpc</a></b>(5)</p>
