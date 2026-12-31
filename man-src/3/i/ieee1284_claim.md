---

title: "ieee1284_claim(3)"
name: "ieee1284_claim"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieee1284_claim/"
description: "ieee1284_claim – claim access to the port"
---

<p>ieee1284_claim – claim access to the port</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;
int ieee1284_claim(struct parport *port);</code></pre><h2>DESCRIPTION</h2>
<p>With the exception of <b><a href="/docs/linux/man/3-ieee1284_get_deviceid/">ieee1284_get_deviceid</a></b>(3), <b>ieee1284_claim</b> must be called on an open port before any other libieee1284 function for accessing a device on it.</p> <h2>RETURN VALUE</h2>
<p><b>E1284_OK</b></p>
<p>Success. Note that, unless the <b>F1284_EXCL</b> flag was specified to start with, the port should be released within a “reasonable” amount of time.</p>
<p><b>E1284_NOMEM</b></p>
<p>There is not enough memory.</p>
<p><b>E1284_INVALIDPORT</b></p>
<p>The <i>port</i> parameter is invalid (for instance, it might not have been opened yet).</p>
<p><b>E1284_SYS</b></p>
<p>There was a problem at the operating system level. The global variable <i>errno</i> has been set appropriately.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ieee1284_release/">ieee1284_release</a></b>(3)</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
