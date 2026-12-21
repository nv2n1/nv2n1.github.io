---

title: "catclose(3)"
name: "catclose"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catclose/"
description: "catopen, catclose – open/close a message catalog"
---

<p>catopen, catclose – open/close a message catalog</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nl_types.h&gt;
nl_catd catopen(const char *name, int flag);
int catclose(nl_catd catalog);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>catopen</b>() opens a message catalog and returns a catalog descriptor. The descriptor remains valid until <b>catclose</b>() or <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2). If a file descriptor is used to implement catalog descriptors, then the <b>FD_CLOEXEC</b> flag will be set.</p>
<p>The argument <i>name</i> specifies the name of the message catalog to be opened. If <i>name</i> specifies an absolute path (i.e., contains a '/'), then <i>name</i> specifies a pathname for the message catalog. Otherwise, the environment variable <b>NLSPATH</b> is used with <i>name</i> substituted for <b>%N</b> (see <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)). It is unspecified whether <b>NLSPATH</b> will be used when the process has root privileges. If <b>NLSPATH</b> does not exist in the environment, or if a message catalog cannot be opened in any of the paths specified by it, then an implementation defined path is used. This latter default path may depend on the <b>LC_MESSAGES</b> locale setting when the <i>flag</i> argument is <b>NL_CAT_LOCALE</b> and on the <b>LANG</b> environment variable when the <i>flag</i> argument is 0. Changing the <b>LC_MESSAGES</b> part of the locale may invalidate open catalog descriptors.</p>
<p>The <i>flag</i> argument to <b>catopen</b>() is used to indicate the source for the language to use. If it is set to <b>NL_CAT_LOCALE</b>, then it will use the current locale setting for <b>LC_MESSAGES</b>. Otherwise, it will use the <b>LANG</b> environment variable.</p>
<p>The function <b>catclose</b>() closes the message catalog identified by <i>catalog</i>. It invalidates any subsequent references to the message catalog defined by <i>catalog</i>.</p> <h2>RETURN VALUE</h2>
<p>The function <b>catopen</b>() returns a message catalog descriptor of type <i>nl_catd</i> on success. On failure, it returns <i>(nl_catd) -1</i> and sets <i>errno</i> to indicate the error. The possible error values include all possible values for the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) call.</p>
<p>The function <b>catclose</b>() returns 0 on success, or -1 on failure.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LC_MESSAGES</b></dt> 
<dd>May be the source of the <b>LC_MESSAGES</b> locale setting, and thus determine the language to use if <i>flag</i> is set to <b>NL_CAT_LOCALE</b>.</dd> 
<dt><b>LANG</b></dt> 
<dd>The language to use if <i>flag</i> is 0.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>catopen ()</td> <td>Thread safety</td> <td>MT-Safe env</td> </tr> <tr> <td>catclose ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The above is the POSIX.1 description. The glibc value for <b>NL_CAT_LOCALE</b> is 1. The default path varies, but usually looks at a number of places below <i>/usr/share/locale</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-catgets/">catgets</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3)</p>
