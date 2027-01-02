---
title: "Memcached::libmemcached::memcached_stats(3)"
name: "memcached-libmemcached-memcached_stats"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_stats/"
description: "memcached_stat, memcached_stat_servername, memcached_stat_get_value, memcached_stat_get_keys – Get memcached statistics"
---

<p>memcached_stat, memcached_stat_servername, memcached_stat_get_value, memcached_stat_get_keys – Get memcached statistics</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  memcached_stat_st *memcached_stat (memcached_st *ptr,
                                     char *args,
                                     memcached_return_t *error);
  memcached_return_t memcached_stat_servername (memcached_stat_st *stat,
                                                char *args, 
                                                const char *hostname,
                                                unsigned int port);
  char *
    memcached_stat_get_value (memcached_st *ptr,
                              memcached_stat_st *stat, 
                              const char *key,
                              memcached_return_t *error);
  char ** 
    memcached_stat_get_keys (memcached_st *ptr,
                             memcached_stat_st *stat, 
                             memcached_return_t *error);</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) has the ability to query a memcached server (or collection of servers) for their current state. Queries to find state return a &quot;memcached_stat_st&quot; structure. You are responsible for freeing this structure. While it is possible to access the structure directly it is not advisable. &lt;<b>memcached_stat_get_value()</b> has been provided to query the structure.</p>
<p><b>memcached_stat()</b> fetches an array of &quot;memcached_stat_st&quot; structures containing the state of all available memcached servers. The return value must be freed by the calling application. If called with the &quot;MEMCACHED_BEHAVIOR_USE_UDP&quot; behavior set, a NULL value is returned and the error parameter is set to &quot;MEMCACHED_NOT_SUPPORTED&quot;.</p>
<p><b>memcached_stat_servername()</b> can be used standalone without a &quot;memcached_st&quot; to obtain the state of a particular server. &quot;args&quot; is used to define a particular state object (a list of these are not provided for by either the <b>memcached_stat_get_keys()</b> call nor are they defined in the memcached protocol). You must specify the hostname and port of the server you want to obtain information on.</p>
<p><b>memcached_stat_get_value()</b> returns the value of a particular state key. You specify the key you wish to obtain. The key must be null terminated.</p>
<p><b>memcached_stat_get_keys()</b> returns a list of keys that the server has state objects on. You are responsible for freeing this list.</p>
<p>A command line tool, <b><a href="/docs/linux/man/1-memstat/">memstat</a></b>(1), is provided so that you do not have to write an application to do this.</p> <h2>RETURN</h2>
<p>Varies, see particular functions.</p>
<p>Any method returning a &quot;memcached_stat_st&quot; expects you to free the memory allocated for it.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
