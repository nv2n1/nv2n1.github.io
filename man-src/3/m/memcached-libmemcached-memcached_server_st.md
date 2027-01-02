---
title: "Memcached::libmemcached::memcached_server_st(3)"
name: "memcached-libmemcached-memcached_server_st"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_server_st/"
description: "memcached_server_list_free, memcached_server_list_append, memcached_server_list_count, memcached_servers_parse – Manage server list"
---

<p>memcached_server_list_free, memcached_server_list_append, memcached_server_list_count, memcached_servers_parse – Manage server list</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  const memcached_server_instance_st
    memcached_server_list (memcached_st *ptr);
  void memcached_server_list_free (memcached_server_list_st list);
  memcached_server_list_st
    memcached_server_list_append (memcached_server_list_st list, 
                                  const char *hostname,
                                  unsigned int port, 
                                  memcached_return_t *error);
  uint32_t memcached_server_list_count (memcached_server_list_st list);
  memcached_server_list_st memcached_servers_parse (const char *server_strings);
  const char *memcached_server_error (memcached_server_instance_st instance);
  DEPRECATED
  void memcached_server_error_reset (memcached_server_instance_st list);</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) operates on a list of hosts which are stored in memcached_server_st structures. You should not modify these structures directly. Functions are provided to modify these structures (and more can be added, just ask!).</p>
<p><b>memcached_server_list()</b> is used to provide an array of all defined hosts. This was incorrectly documented as &quot;requiring <b>free()</b>&quot; up till version 0.39.</p>
<p><b>memcached_server_list_free()</b> deallocates all memory associated with the array of memcached_server_st that you passed to it.</p>
<p><b>memcached_server_list_append()</b> adds a server to the end of a memcached_server_st array. On error null will be returned and the memcached_return_t pointer you passed into the function will be set with the appropriate error. If the value of port is zero, it is set to the default port of a memcached server.</p>
<p><b>memcached_servers_parse()</b> takes a string, the type that is used for the command line applications, and parse it to an array of memcached_server_st. The example is &quot;localhost, foo:555, foo, bar&quot;. All hosts except foo:555 will be set to the default port, while that host will have a port of 555.</p>
<p><b>memcached_server_error()</b> can be used to look at the text of the last error message sent by the server to to the client.</p>
<p>Before version 0.39 theses functions used a memcache_server_st *. In 0.39 memcached_server_st * was aliased to memcached_server_list_st. This was done for a style reason/to help clean up some concepts in the code.</p> <h2>RETURN</h2>
<p>Varies, see particular functions.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
