---
title: "semanage_bool(3)"
name: "semanage_bool"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_bool/"
description: "semanage_bool – SELinux Policy Booleans Management API"
---

<p>semanage_bool – SELinux Policy Booleans Management API</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semanage/boolean_record.h&gt;
#include &lt;semanage/booleans_active.h&gt;
#include &lt;semanage/booleans_policy.h&gt;
#include &lt;semanage/booleans_local.h&gt;</code></pre><p>This object contains properties associated with a SELinux policy boolean</p><p>For details on a specific function, see its manual page.</p><h2>Record API Overview</h2>
<p><b>semanage_bool_create</b>(3)<b>-</b> <br/> create a boolean</p>

<p><b>semanage_bool_free</b>(3)<b>-</b> <br/> release resources for this boolean</p>

<p><b>semanage_bool_key_create</b>(3)<b>-</b> <br/> create a key, which can be used to identify a boolean</p>

<p><b>semanage_bool_key_free</b>(3)<b>-</b> <br/> release resources for this boolean key</p>

<p><b>semanage_bool_key_extract</b>(3)<b>-</b> <br/> create a key matching this boolean</p>

<p><b>semanage_bool_clone</b>(3)<b>-</b> <br/> create an identical boolean (deep-copy clone)</p>

<p><b>semanage_bool_compare</b>(3)<b>-</b> <br/> compare this boolean to the provided key</p>

<p><b>semanage_bool_compare2</b>(3)<b>-</b> <br/> compare this boolean to another</p>

 <h2>Properties API Overview</h2>
<p><b>semanage_bool_get_name</b>(3)<b>-</b> <br/> return the name of this boolean</p>

<p><b>semanage_bool_set_name</b>(3)<b>-</b> <br/> set the name of this boolean</p>

<p><b>semanage_bool_get_value</b>(3)<b>-</b> <br/> return the value of this boolean</p>

<p><b>semanage_bool_set_value</b>(3)<b>-</b> <br/> set the value of this boolean</p>

 <h2>Record Store API Overview</h2>
<p><b>semanage_bool_modify_local</b>(3)<b>-</b> <br/> add or update a boolean in the local store</p>

<p><b>semanage_bool_set_active</b>(3)<b>-</b> <br/> update a boolean in the currently active policy</p>

<p><b>semanage_bool_del_local</b>(3)<b>-</b> <br/> delete a boolean from the local store</p>

<p><b>semanage_bool_exists</b>(3)<b>-</b> <br/> check if a boolean is defined in the persistent policy</p>

<p><b>semanage_bool_exists_local</b>(3)<b>-</b> <br/> check if a boolean is defined in the local store</p>

<p><b>semanage_bool_exists_active</b>(3)<b>-</b> <br/> check if a boolean is defined in the currently active policy</p>

<p><b>semanage_bool_query</b>(3)<b>-</b> <br/> query a boolean in the persistent policy</p>

<p><b>semanage_bool_query_local</b>(3)<b>-</b> <br/> query a boolean in the local store</p>

<p><b>semanage_bool_query_active</b>(3)<b>-</b> <br/> query a boolean in the currently active policy</p>

<p><b>semanage_bool_count</b>(3)<b>-</b> <br/> count the number of booleans defined in the persistent policy</p>

<p><b>semanage_bool_count_local</b>(3)<b>-</b> <br/> count the number of booleans defined in the local store</p>

<p><b>semanage_bool_count_active</b>(3)<b>-</b> <br/> count the number of booleans defined in the currently active policy</p>

<p><b>semanage_bool_iterate</b>(3)<b>-</b> <br/> execute a callback for each boolean in the persistent policy</p>

<p><b>semanage_bool_iterate_local</b>(3)<b>-</b> <br/> execute a callback for each boolean in the local store</p>

<p><b>semanage_bool_iterate_active</b>(3)<b>-</b> <br/> execute a callback for each boolean in the currently active policy</p>

<p><b>semanage_bool_list</b>(3)<b>-</b> <br/> return an array containing all booleans in the persistent policy</p>

<p><b>semanage_bool_list_local</b>(3)<b>-</b> <br/> return an array containing all booleans in the local store</p>

<p><b>semanage_bool_list_active</b>(3)<b>-</b> <br/> return an array containing all booleans in the currently active policy</p>
