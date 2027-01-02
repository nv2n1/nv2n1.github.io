---
title: "semanage_seuser(3)"
name: "semanage_seuser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_seuser/"
description: "semanage_seuser – Linux UID to SELinux User Management API"
---

<p>semanage_seuser – Linux UID to SELinux User Management API</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semanage/seuser_record.h&gt;
#include &lt;semanage/seusers_policy.h&gt;
#include &lt;semanage/seusers_local.h&gt;</code></pre><p>This object contains properties associated with a Unix user. Typically many Unix users are mapped to the same SELinux user. See semanage_user(3) for overview of the SELinux user API.</p><p>For details on a specific function, see its manual page.</p><h2>Record API Overview</h2>
<p><b>semanage_seuser_create</b>(3)<b>-</b> <br/> create a seuser</p>

<p><b>semanage_seuser_free</b>(3)<b>-</b> <br/> release resources for this seuser</p>

<p><b>semanage_seuser_key_create</b>(3)<b>-</b> <br/> create a key, which can be used to identify a seuser</p>

<p><b>semanage_seuser_key_free</b>(3)<b>-</b> <br/> release resources for this seuser key</p>

<p><b>semanage_seuser_key_extract</b>(3)<b>-</b> <br/> create a key matching this seuser</p>

<p><b>semanage_seuser_clone</b>(3)<b>-</b> <br/> create an identical seuser (deep-copy clone)</p>

<p><b>semanage_seuser_compare</b>(3)<b>-</b> <br/> compare this seuser to the provided key</p>

<p><b>semanage_seuser_compare2</b>(3)<b>-</b> <br/> compare this seuser to another</p>
 <h2>Properties API Overview</h2>
<p><b>semanage_seuser_get_name</b>(3)<b>-</b> <br/> return the name of this seuser</p>

<p><b>semanage_user_set_name</b>(3)<b>-</b> <br/> set the name of this seuser</p>

<p><b>semanage_seuser_get_sename</b>(3)<b>-</b> <br/> return the name of the (SELinux) user mapped to this seuser</p>

<p><b>semanage_user_set_sename</b>(3)<b>-</b> <br/> set the name of the (SELinux) user mapped to this seuser</p>

<p><b>semanage_user_get_mlsrange</b>(3)<b>-</b> <br/> return a the range of valid MLS sensitivities and categories for this user</p>

<p><b>semanage_user_set_mlsrange</b>(3)<b>-</b> <br/> set the range of valid MLS sensitivities and categories for this user</p>
 <h2>Record Store API Overview</h2>
<p><b>semanage_seuser_modify_local</b>(3)<b>-</b> <br/> add or update a seuser in the local store</p>

<p><b>semanage_seuser_del_local</b>(3)<b>-</b> <br/> delete a seuser from the local store</p>

<p><b>semanage_seuser_exists</b>(3)<b>-</b> <br/> check if a seuser is defined in the persistent policy</p>

<p><b>semanage_seuser_exists_local</b>(3)<b>-</b> <br/> check if a seuser is defined in the local store</p>

<p><b>semanage_seuser_query</b>(3)<b>-</b> <br/> query a seuser in the persistent policy</p>

<p><b>semanage_seuser_query_local</b>(3)<b>-</b> <br/> query a seuser in the local store</p>

<p><b>semanage_seuser_count</b>(3)<b>-</b> <br/> count the number of seusers defined in the persistent policy</p>

<p><b>semanage_seuser_count_local</b>(3)<b>-</b> <br/> count the number of seusers defined in the local store</p>

<p><b>semanage_seuser_iterate</b>(3)<b>-</b> <br/> execute a callback for each seuser in the persistent policy</p>

<p><b>semanage_seuser_iterate_local</b>(3)<b>-</b> <br/> execute a callback for each seuser in the local store</p>

<p><b>semanage_seuser_list</b>(3)<b>-</b> <br/> return an array containing all seusers in the persistent policy</p>

<p><b>semanage_seuser_list_local</b>(3)<b>-</b> <br/> return an array containing all seusers in the local store</p>
