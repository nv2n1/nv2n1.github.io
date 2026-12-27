---
title: "globus_xio_net_manager_get_task_id(3)"
name: "globus_xio_net_manager_get_task_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_net_manager_get_task_id/"
description: "globus_xio_net_manager_driver – Globus XIO Net Manager Driver"
---

<p>globus_xio_net_manager_driver – Globus XIO Net Manager Driver</p>
<p> <br/> - Net Manager XIO Driver.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_xio_net_manager_cntl_t { GLOBUS_XIO_NET_MANAGER_SET_TASK_ID, GLOBUS_XIO_NET_MANAGER_GET_TASK_ID }</p><h3>Functions</h3><pre><code>globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_NET_MANAGER_SET_TASK_ID, const char *task_id)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_NET_MANAGER_GET_TASK_ID, const char **task_id)</code></pre><h2>Detailed Description</h2>
<p>Net Manager XIO Driver.</p>
<p>The Globus XIO Network Manager Driver interfaces with the globus_net_manager library to integrate network manager functionality within the globus_xio network stack. The list of network managers and their options are configured by calling the GLOBUS_XIO_SET_STRING_OPTIONS attr_cntl with a string of attributes. The attribute names &quot;task-id&quot;, &quot;service&quot;, and &quot;manager&quot; are handled by this driver. Other attributes are interpreted as the attributes to pass on the most recently parsed value of the &quot;manager&quot; attribute. For example:</p>

<pre>manager=first;arg=foo;another-arg=bar;manager=second;yet-another=baz</pre>
<p> <br/> will create a <b>context </b> containing the network managers &quot;first&quot; and &quot;second&quot;. It will synthesize <b>network manager attributes </b> (scope, name, value) containing:</p>

<p>(first, arg, foo)</p>

<p>(first, another-arg, bar)</p>

<p>(second, yet-another, baz)</p>

<p>and pass these, along with transport-specific attributes, to the network managers when their functions are called.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_net_manager_cntl_t</b></h3>
<p>doxygen varargs filter stuff Network driver specific cntls</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_NET_MANAGER_SET_TASK_ID </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_NET_MANAGER_GET_TASK_ID </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_NET_MANAGER_GET_TASK_ID</b> , const char ** task_id)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the task id associated with this XIO handle.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_NET_MANAGER_SET_TASK_ID</b> , const char * task_id)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the task id associated with this XIO handle.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_net_manager from the source code.</p>
