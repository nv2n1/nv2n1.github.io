---

title: "ieee1284_unref(3)"
name: "ieee1284_unref"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieee1284_unref/"
description: "ieee1284_ref, ieee1284_unref – modify a port's reference count"
---

<p>ieee1284_ref, ieee1284_unref – modify a port's reference count</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;
int ieee1284_ref(struct parport *port);
int ieee1284_unref(struct parport *port);</code></pre><h2>DESCRIPTION</h2>
<p>If you want to free the port list from <b>ieee1284_find_ports</b> but open one of the ports later on, you will need to prevent it from being destroyed in <b>ieee1284_free_ports</b>. Each port has a reference count, and you can use <b>ieee1284_ref</b> to increment it and <b>ieee1284_unref</b> to decrement it.</p>
<p>If you use <b>ieee1284_ref</b> at any stage, you must later call <b>ieee1284_unref</b> to relinquish the extra reference. If you do not do this, the resources associated with the port will not be cleaned up.</p>
<p>If you have not previously used <b>ieee1284_ref</b> on a port, you must not use <b>ieee1284_unref</b> on it.</p> <h2>RETURN VALUE</h2>
<p>These functions return the number of references held after the increment or decrement.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ieee1284_open/">ieee1284_open</a></b>(3)</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
