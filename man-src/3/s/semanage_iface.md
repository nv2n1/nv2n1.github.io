---
title: "semanage_iface(3)"
name: "semanage_iface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_iface/"
description: "semanage_iface – SELinux Network Interfaces Management API"
---

<p>semanage_iface – SELinux Network Interfaces Management API</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semanage/iface_record.h&gt;
#include &lt;semanage/interfaces_policy.h&gt;
#include &lt;semanage/interfaces_local.h&gt;</code></pre><p>This object contains properties associated with a network interface.</p><p>For details on a specific function, see its manual page.</p><h2>Record API Overview</h2>
<p><b>semanage_iface_create</b>(3)<b>-</b> <br/> create an interface</p>

<p><b>semanage_iface_free</b>(3)<b>-</b> <br/> release resources for this interface</p>

<p><b>semanage_iface_key_create</b>(3)<b>-</b> <br/> create a key, which can be used to identify an interface</p>

<p><b>semanage_iface_key_free</b>(3)<b>-</b> <br/> release resources for this interface key</p>

<p><b>semanage_iface_key_extract</b>(3)<b>-</b> <br/> create a key matching this interface</p>

<p><b>semanage_iface_clone</b>(3)<b>-</b> <br/> create an identical interface (deep-copy clone)</p>

<p><b>semanage_iface_compare</b>(3)<b>-</b> <br/> compare this interface to the provided key</p>

<p><b>semanage_iface_compare2</b>(3)<b>-</b> <br/> compare this interface to another</p>
 <h2>Properties API Overview</h2>
<p><b>semanage_iface_get_name</b>(3)<b>-</b> <br/> return the name of this interface</p>

<p><b>semanage_iface_set_name</b>(3)<b>-</b> <br/> set the name of this interface</p>

<p><b>semanage_iface_get_ifcon</b>(3)<b>-</b> <br/> return the SELinux context associated with this interface</p>

<p><b>semanage_iface_set_ifcon</b>(3)<b>-</b> <br/> set the SELinux context associated with this interface</p>

<p><b>semanage_iface_get_msgcon</b>(3)<b>-</b> <br/> return the SELinux context associated with packets sent over this interface</p>

<p><b>semanage_iface_set_msgcon</b>(3)<b>-</b> <br/> set the SELinux context associated with packets sent over this interface</p>
 <h2>Record Store API Overview</h2>
<p><b>semanage_iface_modify_local</b>(3)<b>-</b> <br/> add or update an interface in the local store</p>

<p><b>semanage_iface_del_local</b>(3)<b>-</b> <br/> delete an interface from the local store</p>

<p><b>semanage_iface_exists</b>(3)<b>-</b> <br/> check if an interface is defined in the persistent policy</p>

<p><b>semanage_iface_exists_local</b>(3)<b>-</b> <br/> check if an interface is defined in the local store</p>

<p><b>semanage_iface_query</b>(3)<b>-</b> <br/> query an interface in the persistent policy</p>

<p><b>semanage_iface_query_local</b>(3)<b>-</b> <br/> query an interface in the local store</p>

<p><b>semanage_iface_count</b>(3)<b>-</b> <br/> count the number of interfaces defined in the persistent policy</p>

<p><b>semanage_iface_count_local</b>(3)<b>-</b> <br/> count the number of interfaces defined in the local store</p>

<p><b>semanage_iface_iterate</b>(3)<b>-</b> <br/> execute a callback for each interface in the persistent policy</p>

<p><b>semanage_iface_iterate_local</b>(3)<b>-</b> <br/> execute a callback for each interface in the local store</p>

<p><b>semanage_iface_list</b>(3)<b>-</b> <br/> return an array containing all interfaces in the persistent policy</p>

<p><b>semanage_iface_list_local</b>(3)<b>-</b> <br/> return an array containing all interfaces in the local store</p>
