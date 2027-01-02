---
title: "Memcached::libmemcached::memcached_quit(3)"
name: "memcached-libmemcached-memcached_quit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_quit/"
description: "memcached_quit – Disconnect from all servers"
---

<p>memcached_quit – Disconnect from all servers</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  void memcached_quit (memcached_st *ptr);</code></pre><h2>DESCRIPTION</h2>
<p><b>memcached_quit()</b> will disconnect you from all currently connected servers. It will also reset the state of the connection (ie, any <b>memcached_fetch()</b> you are in the middle of will be terminated). This function is called automatically when you call <b>memcached_free()</b> on the &quot;memcached_st&quot; structure.</p>
<p>You do not need to call this on your own. All operations to change server hashes and parameters will handle connections to the server for you. This function is provided mainly so that you can timeout your connections or reset connections during the middle of a <b>memcached_fetch()</b>.</p> <h2>RETURN</h2>
<p>A value of type &quot;memcached_return&quot; is returned On success that value will be &quot;MEMCACHED_SUCCESS&quot;. Use <b>memcached_strerror()</b> to translate this value to a printable string.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
