---

title: "ieee1284_close(3)"
name: "ieee1284_close"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieee1284_close/"
description: "ieee1284_close – close an open port"
---

<p>ieee1284_close – close an open port</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;
int ieee1284_close(struct parport *port);</code></pre><h2>DESCRIPTION</h2>
<p>To close an open port and free any resources associated with it, call <b>ieee1284_close</b>.</p> <h2>RETURN VALUE</h2>
<p><b>E1284_OK</b></p>
<p>The port is now closed.</p>
<p><b>E1284_INVALIDPORT</b></p>
<p>The <i>port</i> parameter is invalid (perhaps it is not open, for instance).</p>
<p><b>E1284_SYS</b></p>
<p>There was a problem at the operating system level. The global variable <i>errno</i> has been set appropriately.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ieee1284_open/">ieee1284_open</a></b>(3)</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
