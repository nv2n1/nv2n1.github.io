---
title: "semanage_node(3)"
name: "semanage_node"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_node/"
description: "semanage_node – SELinux Network Nodes Management API"
---

<p>semanage_node – SELinux Network Nodes Management API</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semanage/node_record.h&gt;
#include &lt;semanage/nodes_policy.h&gt;
#include &lt;semanage/nodes_local.h&gt;</code></pre><p>This object contains properties associated with a network node.</p><p>For details on a specific function, see its manual page.</p><h2>Record API Overview</h2>
<p><b>semanage_node_create</b>(3)<b>-</b> <br/> create a node</p>

<p><b>semanage_node_free</b>(3)<b>-</b> <br/> release resources for this node</p>

<p><b>semanage_node_key_create</b>(3)<b>-</b> <br/> create a key, which can be used to identify a node</p>

<p><b>semanage_node_key_free</b>(3)<b>-</b> <br/> release resources for this node key</p>

<p><b>semanage_node_key_extract</b>(3)<b>-</b> <br/> create a key matching this node</p>

<p><b>semanage_node_clone</b>(3)<b>-</b> <br/> create an identical node (deep-copy clone)</p>

<p><b>semanage_node_compare</b>(3)<b>-</b> <br/> compare this node to the provided key</p>

<p><b>semanage_node_compare2</b>(3)<b>-</b> <br/> compare this node to another</p>
 <h2>Properties API Overview</h2>
<p><b>semanage_node_get_addr</b>(3)<b>-</b> <br/> return the IP address of this node in string representation</p>

<p><b>semanage_node_set_addr</b>(3)<b>-</b> <br/> set the IP address of this node from the provided string representation and protocol</p>

<p><b>semanage_node_get_addr_bytes</b>(3)<b>-</b> <br/> return the IP address of this node as a byte array in network byte order</p>

<p><b>semanage_node_set_addr_bytes</b>(3)<b>-</b> <br/> set the IP address of this node from the provided byte array in network byte order</p>

<p><b>semanage_node_get_mask</b>(3)<b>-</b> <br/> return the IP mask of this node in string representation</p>

<p><b>semanage_node_set_mask</b>(3)<b>-</b> <br/> set the IP mask of this node from the provided string representation and protocol version</p>

<p><b>semanage_node_get_mask_bytes</b>(3)<b>-</b> <br/> return the IP mask of this node as a byte array in network byte order</p>

<p><b>semanage_node_set_mask_bytes</b>(3)<b>-</b> <br/> set the IP mask of this node from the provided byte array in network byte order</p>

<p><b>semanage_node_get_proto</b>(3)<b>-</b> <br/> return the IP protocol version for this node</p>

<p><b>semanage_node_get_proto_str</b>(3)<b>-</b> <br/> return a string representation of the given node protocol</p>

<p><b>semanage_node_set_proto</b>(3)<b>-</b> <br/> set the IP protocol version for this node</p>

<p><b>semanage_node_get_con</b>(3)<b>-</b> <br/> return the SELinux context associated with this node</p>

<p><b>semanage_node_set_con</b>(3)<b>-</b> <br/> set the SELinux context associated with this node</p>
 <h2>Record Store API Overview</h2>
<p><b>semanage_node_modify_local</b>(3)<b>-</b> <br/> add or update an interface in the local store</p>

<p><b>semanage_node_del_local</b>(3)<b>-</b> <br/> delete an interface from the local store</p>

<p><b>semanage_node_exists</b>(3)<b>-</b> <br/> check if an interface is defined in the persistent policy</p>

<p><b>semanage_node_exists_local</b>(3)<b>-</b> <br/> check if an interface is defined in the local store</p>

<p><b>semanage_node_query</b>(3)<b>-</b> <br/> query an interface in the persistent policy</p>

<p><b>semanage_node_query_local</b>(3)<b>-</b> <br/> query an interface in the local store</p>

<p><b>semanage_node_count</b>(3)<b>-</b> <br/> count the number of nodes defined in the persistent policy</p>

<p><b>semanage_node_count_local</b>(3)<b>-</b> <br/> count the number of nodes defined in the local store</p>

<p><b>semanage_node_iterate</b>(3)<b>-</b> <br/> execute a callback for each interface in the persistent policy</p>

<p><b>semanage_node_iterate_local</b>(3)<b>-</b> <br/> execute a callback for each interface in the local store</p>

<p><b>semanage_node_list</b>(3)<b>-</b> <br/> return an array containing all nodes in the persistent policy</p>

<p><b>semanage_node_list_local</b>(3)<b>-</b> <br/> return an array containing all nodes in the local store</p>
