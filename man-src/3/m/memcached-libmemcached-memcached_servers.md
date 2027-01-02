---
title: "Memcached::libmemcached::memcached_servers(3)"
name: "memcached-libmemcached-memcached_servers"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_servers/"
description: "memcached_server_count, memcached_server_list, memcached_server_add, memcached_server_push, memcached_server_get_last_disconnect, memcached_server_cursor – Manage server list"
---

<p>memcached_server_count, memcached_server_list, memcached_server_add, memcached_server_push, memcached_server_get_last_disconnect, memcached_server_cursor – Manage server list</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  uint32_t memcached_server_count (memcached_st *ptr);
  memcached_return_t
    memcached_server_add (memcached_st *ptr,
                          const char *hostname,
                          in_port_t port);
  memcached_return_t
    memcached_server_add_udp (memcached_st *ptr,
                              const char *hostname,
                              in_port_t port);
  memcached_return_t
    memcached_server_add_unix_socket (memcached_st *ptr,
                                      const char *socket);
  memcached_return_t
    memcached_server_push (memcached_st *ptr,
                           const memcached_server_st *list);
  memcached_server_instance_st
    memcached_server_by_key (const memcached_st *ptr,
                             const char *key,
                             size_t key_length,
                             memcached_return_t *error);
  memcached_server_instance_st
    memcached_server_get_last_disconnect (const memcached_st *ptr)
  memcached_return_t
    memcached_server_cursor(const memcached_st *ptr,
                            const memcached_server_fn *callback,
                            void *context,
                            uint32_t number_of_callbacks);</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) performs operations on a list of hosts. The order of these hosts determine routing to keys. Functions are provided to add keys to memcached_st structures. To manipulate lists of servers see <b><a href="/docs/linux/man/3-memcached_server_st/">memcached_server_st</a></b>(3).</p>
<p><b>memcached_server_count()</b> provides you a count of the current number of servers being used by a &quot;memcached_st&quot; structure.</p>
<p><b>memcached_server_add()</b> pushes a single TCP server into the &quot;memcached_st&quot; structure. This server will be placed at the end. Duplicate servers are allowed, so duplication is not checked. Executing this function with the &quot;MEMCACHED_BEHAVIOR_USE_UDP&quot; behavior set will result in a &quot;MEMCACHED_INVALID_HOST_PROTOCOL&quot;.</p>
<p><b>memcached_server_add_udp()</b> pushes a single UDP server into the &quot;memcached_st&quot; structure. This server will be placed at the end. Duplicate servers are allowed, so duplication is not checked. Executing this function with out setting the &quot;MEMCACHED_BEHAVIOR_USE_UDP&quot; behavior will result in a &quot;MEMCACHED_INVALID_HOST_PROTOCOL&quot;.</p>
<p><b>memcached_server_add_unix_socket()</b> pushes a single UNIX socket into the &quot;memcached_st&quot; structure. This UNIX socket will be placed at the end. Duplicate servers are allowed, so duplication is not checked. The length of the filename must be one character less then MEMCACHED_MAX_HOST_LENGTH.</p>
<p><b>memcached_server_push()</b> pushes an array of &quot;memcached_server_st&quot; into the &quot;memcached_st&quot; structure. These servers will be placed at the end. Duplicate servers are allowed, so duplication is not checked. A copy is made of structure so the list provided (and any operations on the list) are not saved.</p>
<p><b>memcached_server_by_key()</b> allows you to provide a key and retrieve the server which would be used for assignment. This structure is cloned from its original structure and must be freed. If NULL is returned you should consult *error. The returning structure should be freed with <b>memcached_server_free()</b>.</p>
<p><b>memcached_server_get_last_disconnect()</b> returns a pointer to the last server for which there was a connection problem. It does not mean this particular server is currently dead but if the library is reporting a server is, the returned server is a very good candidate.</p>
<p><b>memcached_server_cursor()</b> takes a memcached_st and loops through the list of hosts currently in the cursor calling the list of callback functions provided. You can optionally pass in a value via context which will be provided to each callback function. An error return from any callback will terminate the loop. <b>memcached_server_cursor()</b> is passed the original caller memcached_st in its current state.</p> <h2>RETURN</h2>
<p>Varies, see particular functions.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
