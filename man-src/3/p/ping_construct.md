---
title: "ping_construct(3)"
name: "ping_construct"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ping_construct/"
description: "ping_construct – Constructor for the liboping class"
---

<p>ping_construct – Constructor for the liboping class</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;oping.h&gt;
  pingobj_t *ping_construct (void);
  void       ping_destroy   (pingobj_t *obj);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ping_construct</b> constructor allocates the memory necessary for a liboping object, initializes that memory and returns a pointer to it.</p>
<p>The <b>ping_destroy</b> iterates over all hosts associated with the liboping object <i>obj</i>, closes the sockets, removes the hosts and frees <i>obj</i>'s memory.</p> <h2>RETURN VALUE</h2>
<p>The <b>ping_construct</b> constructor returns a pointer to the allocated memory or NULL if no memory could be allocated.</p> <h2>SEE ALSO</h2>
<p><b>ping_setopt</b>(3), <b>ping_send</b>(3), <b>ping_host_add</b>(3), <b>ping_get_error</b>(3), <b>ping_iterator_get</b>(3), <b>liboping</b>(3)</p> <h2>AUTHOR</h2>
<p>liboping is written by Florian &quot;octo&quot; Forster &lt;ff at octo.it&gt;. Its homepage can be found at &lt;http://noping.cc/&gt;.</p>
<p>Copyright (c) 2006-2017 by Florian &quot;octo&quot; Forster.</p>
