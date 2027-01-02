---
title: "ping_host_add(3)"
name: "ping_host_add"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ping_host_add/"
description: "ping_host_add – Add a host to a liboping object"
---

<p>ping_host_add – Add a host to a liboping object</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;oping.h&gt;
  int ping_host_add    (pingobj_t *obj, const char *host);
  int ping_host_remove (pingobj_t *obj, const char *host);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ping_host_add</b> method tries to resolve the <i>host</i> argument, open a socket and associate everything with the liboping object <i>obj</i>.</p>
<p>The <i>obj</i> argument is a pointer to an liboping object, as returned by <b>ping_construct</b>(3).</p>
<p>The <i>host</i> parameter is a '\0' terminated string which is interpreted as a hostname or an IP address. Depending on the address family setting, set with <b>ping_setopt</b>(3), the hostname is resolved to an IPv4 or IPv6 address.</p>
<p>The <b>ping_host_remove</b> method looks for <i>host</i> within <i>obj</i> and remove it if found. It will close the socket and deallocate the memory, too.</p>
<p>The names passed to <b>ping_host_add</b> and <b>ping_host_remove</b> must match. This name can be queried using <b>ping_iterator_get_info</b>(3).</p> <h2>RETURN VALUE</h2>
<p>If <b>ping_host_add</b> succeeds it returns zero. If an error occurs a value less than zero is returned and the last error is saved internally. You can receive the error message using <b>ping_get_error</b>(3).</p>
<p><b>ping_host_remove</b> returns zero upon success and less than zero if it failed. Currently the only reason for failure is that the host isn't found, but this is subject to change. Use <b>ping_get_error</b>(3) to receive the error message.</p> <h2>SEE ALSO</h2>
<p><b>ping_construct</b>(3), <b>ping_setopt</b>(3), <b>ping_get_error</b>(3), <b>liboping</b>(3)</p> <h2>AUTHOR</h2>
<p>liboping is written by Florian &quot;octo&quot; Forster &lt;ff at octo.it&gt;. Its homepage can be found at &lt;http://noping.cc/&gt;.</p>
<p>Copyright (c) 2006-2017 by Florian &quot;octo&quot; Forster.</p>
