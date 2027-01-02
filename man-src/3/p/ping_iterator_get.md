---
title: "ping_iterator_get(3)"
name: "ping_iterator_get"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ping_iterator_get/"
description: "ping_iterator_get, ping_iterator_next – Iterate over all hosts of a liboping object"
---

<p>ping_iterator_get, ping_iterator_next – Iterate over all hosts of a liboping object</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;oping.h&gt;
  pingobj_iter_t *ping_iterator_get (pingobj_t *obj);
  pingobj_iter_t *ping_iterator_next (pingobj_iter_t *iter)</code></pre><h2>DESCRIPTION</h2>
<p>These two functions can be used to iterate over all hosts associated with a liboping object. You can use these methods as follows:</p>

<pre>  pingobj_iter_t *iter;
  for (iter = ping_iterator_get (obj);
       iter != NULL;
       iter = ping_iterator_next (iter))
  {
    ...;
  }
</pre>
<p>To get usable information from an iterator object (which is also an opaque data type, just like the liboping object itself) use <b>ping_iterator_get_info</b>(3) and <b>ping_iterator_get_context</b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>ping_iterator_get</b> returns an iterator for <i>obj</i> or NULL if no host is associated with <i>obj</i>.</p>
<p>The <b>ping_iterator_next</b> returns an iterator for the host following <i>iter</i> or NULL if the last host has been reached.</p> <h2>SEE ALSO</h2>
<p><b>ping_host_add</b>(3), <b>ping_iterator_get_info</b>(3), <b>ping_iterator_get_context</b>(3), <b>liboping</b>(3)</p> <h2>AUTHOR</h2>
<p>liboping is written by Florian &quot;octo&quot; Forster &lt;ff at octo.it&gt;. Its homepage can be found at &lt;http://noping.cc/&gt;.</p>
<p>Copyright (c) 2006-2017 by Florian &quot;octo&quot; Forster.</p>
