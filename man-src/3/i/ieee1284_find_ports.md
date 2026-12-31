---

title: "ieee1284_find_ports(3)"
name: "ieee1284_find_ports"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieee1284_find_ports/"
description: "ieee1284_find_ports – find ports on the system"
---

<p>ieee1284_find_ports – find ports on the system</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;
int ieee1284_find_ports(struct parport_list *list, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>This function should be called before the other libieee1284 functions. This gives the library a chance to look around and see what's available, and gives the program a chance to choose a port to use.</p>
<p>The <i>list</i> is a pointer to a parport_list structure that will be filled in on success.</p>
<p>There are no <i>flags</i> defined; use zero for this parameter.</p> <h2>RETURN VALUE</h2>
<p><b>E1284_OK</b></p>
<p>Success. <i>list</i> is filled in and must be destroyed using <b><a href="/docs/linux/man/3-ieee1284_free_ports/">ieee1284_free_ports</a></b>(3).</p>
<p><b>E1284_NOMEM</b></p>
<p>There is not enough memory available.</p>
<p><b>E1284_NOTIMPL</b></p>
<p>One or more of the supplied flags is not supported in this implementation.</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
