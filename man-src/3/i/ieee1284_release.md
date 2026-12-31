---

title: "ieee1284_release(3)"
name: "ieee1284_release"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieee1284_release/"
description: "ieee1284_release – release a port"
---

<p>ieee1284_release – release a port</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;
void ieee1284_release(struct parport *port);</code></pre><h2>DESCRIPTION</h2>
<p>This function undoes the effect of <b><a href="/docs/linux/man/3-ieee1284_claim/">ieee1284_claim</a></b>(3) by releasing the port for use by other drivers. It is good practice to release the port whenever convenient. If it is never convenient to do so, the <b>F1284_EXCL</b> flag should be specified at initialization.</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
