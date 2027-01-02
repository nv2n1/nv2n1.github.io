---
title: "Memcached::libmemcached::memcached_create(3)"
name: "memcached-libmemcached-memcached_create"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_create/"
description: "memcached_create, memcached_free, memcached_clone, memcached_servers_reset- Create a memcached_st structure"
---

<p>memcached_create, memcached_free, memcached_clone, memcached_servers_reset- Create a memcached_st structure</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  memcached_st *memcached_create (memcached_st *ptr);
  void memcached_free (memcached_st *ptr);
  memcached_st *memcached_clone (memcached_st *destination, memcached_st *source);
  void memcached_servers_reset(memcached_st);</code></pre><h2>DESCRIPTION</h2>
<p><b>memcached_create()</b> is used to create a &quot;memcached_st&quot; structure that will then be used by other <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) functions to communicate with the server. You should either pass a statically declared &quot;memcached_st&quot; to <b>memcached_create()</b> or a NULL. If a NULL passed in then a structure is allocated for you.</p>
<p><b>memcached_clone()</b> is similar to <b><a href="/docs/linux/man/3-memcached_create/">memcached_create</a></b>(3) but it copies the defaults and list of servers from the source &quot;memcached_st&quot;. If you pass a null as the argument for the source to clone, it is the same as a call to <b>memcached_create()</b>. If the destination argument is NULL a &quot;memcached_st&quot; will be allocated for you.</p>
<p><b>memcached_servers_reset()</b> allows you to zero out the list of servers that the memcached_st has.</p>
<p>To clean up memory associated with a &quot;memcached_st&quot; structure you should pass it to <b>memcached_free()</b> when you are finished using it. <b>memcached_free()</b> is the only way to make sure all memory is deallocated when you finish using the structure.</p>
<p>You may wish to avoid using <b><a href="/docs/linux/man/3-memcached_create/">memcached_create</a></b>(3) or <b><a href="/docs/linux/man/3-memcached_clone/">memcached_clone</a></b>(3) with a stack based allocation. The most common issues related to ABI safety involve heap allocated structures.</p> <h2>RETURN</h2>
<p><b>memcached_create()</b> returns a pointer to the memcached_st that was created (or initialized). On an allocation failure, it returns NULL.</p>
<p><b>memcached_clone()</b> returns a pointer to the memcached_st that was created (or initialized). On an allocation failure, it returns NULL.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
