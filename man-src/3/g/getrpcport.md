---

title: "getrpcport(3)"
name: "getrpcport"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getrpcport/"
description: "getrpcport – get RPC port number"
---

<p>getrpcport – get RPC port number</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpc.h&gt;
int getrpcport(const char *host, unsigned long prognum,
               unsigned long versnum, unsigned int proto);</code></pre><h2>DESCRIPTION</h2>
<p><b>getrpcport</b>() returns the port number for version <i>versnum</i> of the RPC program <i>prognum</i> running on <i>host</i> and using protocol <i>proto</i>. It returns 0 if it cannot contact the portmapper, or if <i>prognum</i> is not registered. If <i>prognum</i> is registered but not with version <i>versnum</i>, it will still return a port number (for some version of the program) indicating that the program is indeed registered. The version mismatch will be detected upon the first call to the service.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getrpcport ()</td> <td>Thread safety</td> <td>MT-Safe env locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>BSD, Solaris.</p>
