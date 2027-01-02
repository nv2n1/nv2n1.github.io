---
title: "ping_iterator_get_context(3)"
name: "ping_iterator_get_context"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ping_iterator_get_context/"
description: "ping_iterator_get_context, ping_iterator_set_context – Store host-dependent data"
---

<p>ping_iterator_get_context, ping_iterator_set_context – Store host-dependent data</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;oping.h&gt;
  void *ping_iterator_get_context (pingobj_iter_t *iter);
  void  ping_iterator_set_context (pingobj_iter_t *iter, void *context);</code></pre><h2>DESCRIPTION</h2>
<p><b>ping_iterator_set_context</b> can be used to store host-specific data within the liboping structures. This data can be received again by calling <b>ping_iterator_get_context</b>. The data itself is never touched by liboping. If you call ping_host_remove (see <b>ping_host_add</b>(3)) or ping_destroy (see <b>ping_construct</b>(3)) and the context is not NULL liboping will assume you know what you're doing and simply ignore the fact this might be a memory leak.</p>
<p>The <i>iter</i> argument is an iterator object as returned by <b>ping_iterator_get</b>(3) and ping_iterator_next.</p>
<p>The <i>context</i> argument of <b>ping_iterator_set_context</b> is a pointer to anything and may be NULL.</p> <h2>RETURN VALUE</h2>
<p><b>ping_iterator_get_context</b> returns the same pointer previously passed to <b>ping_iterator_set_context</b> or NULL if <b>ping_iterator_set_context</b> has never been called before.</p> <h2>SEE ALSO</h2>
<p><b>ping_iterator_get</b>(3), <b>ping_construct</b>(3), <b>ping_host_add</b>(3), <b>liboping</b>(3)</p> <h2>AUTHOR</h2>
<p>liboping is written by Florian &quot;octo&quot; Forster &lt;ff at octo.it&gt;. Its homepage can be found at &lt;http://noping.cc/&gt;.</p>
<p>Copyright (c) 2006-2017 by Florian &quot;octo&quot; Forster.</p>
