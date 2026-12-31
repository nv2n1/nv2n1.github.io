---

title: "ieee1284_free_ports(3)"
name: "ieee1284_free_ports"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieee1284_free_ports/"
description: "ieee1284_free_ports – safely deallocate a port list"
---

<p>ieee1284_free_ports – safely deallocate a port list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;
void ieee1284_free_ports(struct parport_list *list);</code></pre><h2>DESCRIPTION</h2>
<p>When the port list will no longer be used, the program should call <b>ieee1284_free_ports</b> giving it a pointer to the parport_list structure that holds the list of ports returned by <b><a href="/docs/linux/man/3-ieee1284_find_ports/">ieee1284_find_ports</a></b>(3). The ports are reference counted with the <b>ieee1284_open</b> and <b>ieee1284_close</b> functions, and so the port list may be freed even if it contains pointers to ports that are still open.</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
