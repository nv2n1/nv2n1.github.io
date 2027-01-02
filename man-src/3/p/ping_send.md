---
title: "ping_send(3)"
name: "ping_send"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ping_send/"
description: "ping_send – Send ICMP echo requests to all associated hosts and wait for ICMP echo responses to arrive"
---

<p>ping_send – Send ICMP echo requests to all associated hosts and wait for ICMP echo responses to arrive</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;oping.h&gt;
  int ping_send (pingobj_t *obj);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ping_send</b> method is the actual workhorse of this library. It crafts ICMP packets for the hosts associated with <i>obj</i> and sends them via the corresponding sockets. It then waits for echo responses and receives them, writing latency information for each host. The method returns after all echo replies have been read or the timeout (set with <b>ping_setopt</b>(3)) is reached.</p>
<p>After this function returns you will most likely iterate over all hosts using <b>ping_iterator_get</b>(3) and ping_iterator_next (described in the same manual page) and call <b>ping_iterator_get_info</b>(3) on each host.</p> <h2>RETURN VALUE</h2>
<p><b>ping_send</b> returns the number of echo replies received or a value less than zero if an error occurred. Use <b>ping_get_error</b>(3) to receive an error message.</p> <h2>SEE ALSO</h2>
<p><b>ping_construct</b>(3), <b>ping_setopt</b>(3), <b>ping_iterator_get</b>(3), <b>ping_iterator_get_info</b>(3), <b>ping_get_error</b>(3), <b>liboping</b>(3)</p> <h2>AUTHOR</h2>
<p>liboping is written by Florian &quot;octo&quot; Forster &lt;ff at octo.it&gt;. Its homepage can be found at &lt;http://noping.cc/&gt;.</p>
<p>Copyright (c) 2006-2017 by Florian &quot;octo&quot; Forster.</p>
