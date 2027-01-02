---
title: "genders_testquery(3)"
name: "genders_testquery"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_testquery/"
description: "genders_testquery – query genders database for a set of nodes"
---

<p>genders_testquery – query genders database for a set of nodes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_testquery(genders_t handle, const char *node, const char *query);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_testquery()</b> tests if the node pointed to by <i>node</i> meets the conditions specified in the query. If <i>node</i> is NULL, the current node is tested. Queries are based on the union, intersection, difference, or complement of genders attributes and values. The query is passed as a string through the <i>query</i> parameter. The set operation union is represented by two pipe symbols ('||'), intersection by two ampersand symbols ('&amp;&amp;'), difference by two minus symbols ('--'), and complement by a tilde ('~'). Set operations are performed left to right. Parentheses may be used to change the order of operations. A list of query examples are listed below. A NULL query retrieves all nodes from the genders database.</p> <h2>EXAMPLES</h2>
<p>The following are example queries that can be passed to <b>genders_testquery()</b>.</p>
<p>Test if a node contains the mgmt or login attribute: <br/> &quot;mgmt||login&quot;</p>
<p>Test if a node is not a login node: <br/> &quot;all--login&quot;</p>
<p>Test if a node is both a login node and ntp server: <br/> &quot;login&amp;&amp;ntpserv&quot;</p>
<p>Test if a node is not a mgmt or login node: <br/> &quot;~(mgmt||login)&quot;</p> <h2>RETURN VALUES</h2>
<p>If the node as met the conditions of the query, 1 is returned. 0 is returned if the node does not meet the conditions of the query. On error, -1 is returned, and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_NOTLOADED</b></dt> 
<dd><b>genders_load_data</b>(3) has not been called to load genders data.</dd> 
<dt><b>GENDERS_ERR_PARAMETERS</b></dt> 
<dd>An incorrect parameter has been passed in.</dd> 
<dt><b>GENDERS_ERR_SYNTAX</b></dt> 
<dd>There is a syntax error in the query.</dd> 
<dt><b>GENDERS_ERR_OUTMEM</b></dt> 
<dd><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) has failed internally, system is out of memory.</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has been destroyed by <b>genders_handle_destroy</b>(3).</dd> 
<dt><b>GENDERS_ERR_INTERNAL</b></dt> 
<dd>An internal system error has occurred.</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_load_data(3), genders_errnum(3), genders_strerror(3)</p>
