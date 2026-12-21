---

title: "catgets(3)"
name: "catgets"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catgets/"
description: "catgets – get message from a message catalog"
---

<p>catgets – get message from a message catalog</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nl_types.h&gt;
char *catgets(nl_catd catalog, int set_number, int message_number,
              const char *message);</code></pre><h2>DESCRIPTION</h2>
<p><b>catgets</b>() reads the message <i>message_number</i>, in set <i>set_number</i>, from the message catalog identified by <i>catalog</i>, where <i>catalog</i> is a catalog descriptor returned from an earlier call to <b><a href="/docs/linux/man/3-catopen/">catopen</a></b>(3). The fourth argument, <i>message</i>, points to a default message string which will be returned by <b>catgets</b>() if the identified message catalog is not currently available. The message-text is contained in an internal buffer area and should be copied by the application if it is to be saved or modified. The return string is always terminated with a null byte ('\0').</p> <h2>RETURN VALUE</h2>
<p>On success, <b>catgets</b>() returns a pointer to an internal buffer area containing the null-terminated message string. On failure, <b>catgets</b>() returns the value <i>message</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>catgets ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p>The <b>catgets</b>() function is available only in libc.so.4.4.4c and above.</p>
<p>The Jan 1987 X/Open Portability Guide specifies a more subtle error return: <i>message</i> is returned if the message catalog specified by <i>catalog</i> is not available, while an empty string is returned when the message catalog is available but does not contain the specified message. These two possible error returns seem to be discarded in SUSv2 in favor of always returning <i>message</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-catopen/">catopen</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3)</p>
