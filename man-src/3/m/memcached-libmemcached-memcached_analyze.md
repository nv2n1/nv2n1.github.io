---
title: "Memcached::libmemcached::memcached_analyze(3)"
name: "memcached-libmemcached-memcached_analyze"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_analyze/"
description: "memcached_analyze – Analyze server information"
---

<p>memcached_analyze – Analyze server information</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  memcached_analysis_st *
    memcached_analyze (memcached_st *ptr,
                       memcached_stat_st *stat,
                       memcached_return_t *error);</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) has the ability to query a memcached server (or collection of servers) for their current state. Queries to find state return a &quot;memcached_analysis_st&quot; structure. You are responsible for freeing this structure.</p>
<p><b>memcached_analyze()</b> analyzes useful information based on the provided servers and sets the result to the &quot;memcached_analysis_st&quot; structure. The return value must be freed by the calling application.</p>
<p>A command line tool, <b><a href="/docs/linux/man/1-memstat/">memstat</a></b>(1) with the option --analyze, is provided so that you do not have to write an application to use this method.</p> <h2>RETURN</h2>
<p>A pointer to the allocated &quot;memcached_analysis_st&quot; structure on success and a NULL pointer on failure. You may inspect the error detail by checking the &quot;memcached_return_t&quot; value.</p>
<p>Any method returning a &quot;memcached_analysis_st&quot; expects you to free the memory allocated for it.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Toru Maesaka, &lt;dev@torum.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
