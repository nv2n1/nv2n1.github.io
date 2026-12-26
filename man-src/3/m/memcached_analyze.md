---

title: "memcached_analyze(3)"
name: "memcached_analyze"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_analyze/"
description: "memcached_analyze – libmemcached Documentation"
---

<p>memcached_analyze – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>typedef struct memcached_analysis_st memcached_analysis_st</b></dt> 

</dl><dl> 
<dt><b>memcached_analysis_st *memcached_analyze(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_stat_st &lt;#_CPPv417memcached_stat_st&gt; *stat, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *error)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>stat</b> -- pointer to a <b>memcached_stat_st</b> &lt;#_CPPv417memcached_stat_st&gt; struct to fill</li> <li><b>error</b> -- pointer to <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>pointer to an allocated and filled out <b>memcached_analysis_t</b> struct</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libmemcached</b> has the ability to query a memcached server (or collection of servers) for their current state. Queries to find state return a <b>memcached_analysis_st</b> structure. You are responsible for freeing this structure.</p>
<p><b>memcached_analyze()</b> analyzes useful information based on the provided servers and sets the result to the <b>memcached_analysis_st</b> structure. The return value must be freed by the calling application.</p>
<p><b>See also:</b></p> <p><b>memstat -a|--analyze [&lt;arg&gt;]</b> A command line tool to analyze a memcached server.</p><h2>RETURN VALUE</h2>
<p>A pointer to the allocated <b>memcached_analysis_st</b> structure on success and a NULL pointer on failure. You may inspect the error detail by checking the <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; value.</p>
<p>Any method returning a <b>memcached_analysis_st</b> expects you to free the memory allocated for it.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
