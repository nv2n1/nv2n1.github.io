---
title: "semanage_port(3)"
name: "semanage_port"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_port/"
description: "semanage_port – SELinux Network Ports Management API"
---

<p>semanage_port – SELinux Network Ports Management API</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semanage/port_record.h&gt;
#include &lt;semanage/ports_policy.h&gt;
#include &lt;semanage/ports_local.h&gt;</code></pre><p>This object contains properties associated with a range of network ports.</p><p>For details on a specific function, see its manual page.</p><h2>Record API Overview</h2>
<p><b>semanage_port_create</b>(3)<b>-</b> <br/> create a port range</p>

<p><b>semanage_port_free</b>(3)<b>-</b> <br/> release resources for this port range</p>

<p><b>semanage_port_key_create</b>(3)<b>-</b> <br/> create a key, which can be used to identify a port range</p>

<p><b>semanage_port_key_free</b>(3)<b>-</b> <br/> release resources for this port range key</p>

<p><b>semanage_port_key_extract</b>(3)<b>-</b> <br/> create a key matching this port range</p>

<p><b>semanage_port_clone</b>(3)<b>-</b> <br/> create an identical port range (deep-copy clone)</p>

<p><b>semanage_port_compare</b>(3)<b>-</b> <br/> compare this port range to the provided key</p>

<p><b>semanage_port_compare2</b>(3)<b>-</b> <br/> compare this port range to another</p>
 <h2>Properties API Overview</h2>
<p><b>semanage_port_get_proto</b>(3)<b>-</b> <br/> return the protocol for this port range</p>

<p><b>semanage_port_get_proto_str</b>(3)<b>-</b> <br/> return a string representation of the given port protocol</p>

<p><b>semanage_port_set_proto</b>(3)<b>-</b> <br/> set the protocol for this port range</p>

<p><b>semanage_port_get_low</b>(3)<b>-</b> <br/> return the low port number for this port range</p>

<p><b>semanage_port_get_high</b>(3)<b>-</b> <br/> return the high port number for this port range</p>

<p><b>semanage_port_set_port</b>(3)<b>-</b> <br/> set the port number (same low and high) for this port range</p>

<p><b>semanage_port_set_range</b>(3)<b>-</b> <br/> set the low and high port number for this port range</p>

<p><b>semanage_port_get_con</b>(3)<b>-</b> <br/> return the SELinux context for this port range</p>

<p><b>semanage_port_set_con</b>(3)<b>-</b> <br/> set the SELinux context for this port range</p>

 <h2>Record Store API Overview</h2>
<p><b>semanage_port_modify_local</b>(3)<b>-</b> <br/> add or update a port range in the local store</p>

<p><b>semanage_port_del_local</b>(3)<b>-</b> <br/> delete a port range from the local store</p>

<p><b>semanage_port_exists</b>(3)<b>-</b> <br/> check if a port range is defined in the persistent policy</p>

<p><b>semanage_port_exists_local</b>(3)<b>-</b> <br/> check if a port range is defined in the local store</p>

<p><b>semanage_port_query</b>(3)<b>-</b> <br/> query a port range in the persistent policy</p>

<p><b>semanage_port_query_local</b>(3)<b>-</b> <br/> query a port range in the local store</p>

<p><b>semanage_port_count</b>(3)<b>-</b> <br/> count the number of port ranges defined in the persistent policy</p>

<p><b>semanage_port_count_local</b>(3)<b>-</b> <br/> count the number of port ranges defined in the local store</p>

<p><b>semanage_port_iterate</b>(3)<b>-</b> <br/> execute a callback for each port range in the persistent policy</p>

<p><b>semanage_port_iterate_local</b>(3)<b>-</b> <br/> execute a callback for each port range in the local store</p>

<p><b>semanage_port_list</b>(3)<b>-</b> <br/> return an array containing all port ranges in the persistent policy</p>

<p><b>semanage_port_list_local</b>(3)<b>-</b> <br/> return an array containing all port ranges in the local store</p>
