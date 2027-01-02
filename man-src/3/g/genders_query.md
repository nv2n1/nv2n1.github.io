---
title: "genders_query(3)"
name: "genders_query"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_query/"
description: "genders_query – query genders database for a set of nodes"
---

<p>genders_query – query genders database for a set of nodes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_query(genders_t handle, char *nodes[], int len, const char *query);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_query()</b> queries the genders database for a set of nodes based on the union, intersection, difference, or complement of genders attributes and values. The query for a set of nodes is passed as a string through the <i>query</i> parameter. The set operation union is represented by two pipe symbols ('||'), intersection by two ampersand symbols ('&amp;&amp;'), difference by two minus symbols ('--'), and complement by a tilde ('~'). Set operations are performed left to right. Parentheses may be used to change the order of operations. A list of query examples are listed below. A NULL query retrieves all nodes from the genders database.</p>
<p>The nodes from the query are stored in the list pointed to by <i>nodes</i>. <i>len</i> indicates the number of nodes that can be stored in the list.</p>
<p>To avoid passing in a list that is not large enough to store all the nodes, <b>genders_getnumnodes</b>(3) should be used to determine the minimum number of elements <i>nodes</i> should be able to store. <b>genders_nodelist_create</b>(3) could be used to create a list that is guaranteed to be large enough to store all of the nodes.</p> <h2>EXAMPLES</h2>
<p>The following are example queries that can be passed to <b>genders_query()</b>.</p>
<p>Determine the set of nodes with the mgmt or login attribute: <br/> &quot;mgmt||login&quot;</p>
<p>Determine the set of nodes that are not login nodes: <br/> &quot;all--login&quot;</p>
<p>Determine the set of nodes that both login nodes and ntp servers: <br/> &quot;login&amp;&amp;ntpserv&quot;</p>
<p>Determine the set of nodes that are not mgmt or login nodes: <br/> &quot;~(mgmt||login)&quot;</p> <h2>RETURN VALUES</h2>
<p>On success, the number of nodes stored in <i>nodes</i> is returned. On error, -1 is returned, and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_NOTLOADED</b></dt> 
<dd><b>genders_load_data</b>(3) has not been called to load genders data.</dd> 
<dt><b>GENDERS_ERR_OVERFLOW</b></dt> 
<dd>The list pointed to by <i>nodes</i> is not large enough to store all the nodes.</dd> 
<dt><b>GENDERS_ERR_PARAMETERS</b></dt> 
<dd>An incorrect parameter has been passed in.</dd> 
<dt><b>GENDERS_ERR_SYNTAX</b></dt> 
<dd>There is a syntax error in the query.</dd> 
<dt><b>GENDERS_ERR_OUTMEM</b></dt> 
<dd><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) has failed internally, system is out of memory.</dd> 
<dt><b>GENDERS_ERR_NULLPTR</b></dt> 
<dd>A null pointer has been found in the list passed in.</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has been destroyed by <b>genders_handle_destroy</b>(3).</dd> 
<dt><b>GENDERS_ERR_INTERNAL</b></dt> 
<dd>An internal system error has occurred.</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_load_data(3), genders_getnumnodes(3), genders_nodelist_create(3), genders_errnum(3), genders_strerror(3)</p>
