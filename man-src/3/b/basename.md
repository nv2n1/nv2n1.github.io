---

title: "basename(3)"
name: "basename"
section: "3"
letter: "b"
url: "/docs/linux/man/3-basename/"
description: "basename, dirname – parse pathname components"
---

<p>basename, dirname – parse pathname components</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgen.h&gt;
char *dirname(char *path);
char *basename(char *path);</code></pre><h2>DESCRIPTION</h2>
<p>Warning: there are two different functions <b>basename</b>(); see below.</p>
<p>The functions <b>dirname</b>() and <b>basename</b>() break a null-terminated pathname string into directory and filename components. In the usual case, <b>dirname</b>() returns the string up to, but not including, the final '/', and <b>basename</b>() returns the component following the final '/'. Trailing '/' characters are not counted as part of the pathname.</p>
<p>If <i>path</i> does not contain a slash, <b>dirname</b>() returns the string &quot;.&quot; while <b>basename</b>() returns a copy of <i>path</i>. If <i>path</i> is the string &quot;/&quot;, then both <b>dirname</b>() and <b>basename</b>() return the string &quot;/&quot;. If <i>path</i> is a null pointer or points to an empty string, then both <b>dirname</b>() and <b>basename</b>() return the string &quot;.&quot;.</p>
<p>Concatenating the string returned by <b>dirname</b>(), a &quot;/&quot;, and the string returned by <b>basename</b>() yields a complete pathname.</p>
<p>Both <b>dirname</b>() and <b>basename</b>() may modify the contents of <i>path</i>, so it may be desirable to pass a copy when calling one of these functions.</p>
<p>These functions may return pointers to statically allocated memory which may be overwritten by subsequent calls. Alternatively, they may return a pointer to some part of <i>path</i>, so that the string referred to by <i>path</i> should not be modified or freed until the pointer returned by the function is no longer required.</p>
<p>The following list of examples (taken from SUSv2) shows the strings returned by <b>dirname</b>() and <b>basename</b>() for different paths:</p> <table> <tr> <td><b>path</b></td> <td><b>dirname</b></td> <td><b>basename</b></td> </tr> <tr> <td>/usr/lib</td> <td>/usr</td> <td>lib</td> </tr> <tr> <td>/usr/</td> <td>/</td> <td>usr</td> </tr> <tr> <td>usr</td> <td>.</td> <td>usr</td> </tr> <tr> <td>/</td> <td>/</td> <td>/</td> </tr> <tr> <td>.</td> <td>.</td> <td>.</td> </tr> <tr> <td>..</td> <td>.</td> <td>..</td> </tr>
</table> <h2>RETURN VALUE</h2>
<p>Both <b>dirname</b>() and <b>basename</b>() return pointers to null-terminated strings. (Do not pass these pointers to <b><a href="/docs/linux/man/3-free/">free</a></b>(3).)</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>basename (), dirname ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>There are two different versions of <b>basename</b>() - the POSIX version described above, and the GNU version, which one gets after</p>

<pre><b>    #define _GNU_SOURCE</b>         /* See feature_test_macros(7) */
<b>    #include &lt;string.h&gt;</b>
</pre><p>The GNU version never modifies its argument, and returns the empty string when <i>path</i> has a trailing slash, and in particular also when it is &quot;/&quot;. There is no GNU version of <b>dirname</b>().</p>
<p>With glibc, one gets the POSIX version of <b>basename</b>() when <i>&lt;libgen.h&gt;</i> is included, and the GNU version otherwise.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>BUGS</h2>
<p>In the glibc implementation, the POSIX versions of these functions modify the <i>path</i> argument, and segfault when called with a static string such as &quot;/usr/&quot;.</p>
<p>Before glibc 2.2.1, the glibc version of <b>dirname</b>() did not correctly handle pathnames with trailing '/' characters, and generated a segfault if given a NULL argument.</p> <h2>EXAMPLES</h2>
<p>The following code snippet demonstrates the use of <b>basename</b>() and <b>dirname</b>(): <br/>
</p>
<pre>char *dirc, *basec, *bname, *dname;
char *path = &quot;/etc/passwd&quot;;
dirc = strdup(path);
basec = strdup(path);
dname = dirname(dirc);
bname = basename(basec);
printf(&quot;dirname=%s, basename=%s\n&quot;, dname, bname);
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-basename/">basename</a></b>(1), <b><a href="/docs/linux/man/1-dirname/">dirname</a></b>(1)</p>
