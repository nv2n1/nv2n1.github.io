---
title: "semanage_user(3)"
name: "semanage_user"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_user/"
description: "semanage_user – SELinux User Management API"
---

<p>semanage_user – SELinux User Management API</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semanage/user_record.h&gt;
#include &lt;semanage/users_policy.h&gt;
#include &lt;semanage/users_local.h&gt;</code></pre><p>This object contains properties associated with a SELinux user. Typically many Unix users are mapped to the same SELinux user. See semanage_seuser(3) for overview of the Unix user API.</p><p>For details on a specific function, see its manual page.</p><h2>Record API Overview</h2>
<p><b>semanage_user_create</b>(3)<b>-</b> <br/> create a user</p>

<p><b>semanage_user_free</b>(3)<b>-</b> <br/> release resources for this user</p>

<p><b>semanage_user_key_create</b>(3)<b>-</b> <br/> create a key, which can be used to identify a user</p>

<p><b>semanage_user_key_free</b>(3)<b>-</b> <br/> release resources for this user key</p>

<p><b>semanage_user_key_extract</b>(3)<b>-</b> <br/> create a key matching this user</p>

<p><b>semanage_user_clone</b>(3)<b>-</b> <br/> create an identical user (deep-copy clone)</p>

<p><b>semanage_user_compare</b>(3)<b>-</b> <br/> compare this user to the provided key</p>

<p><b>semanage_user_compare2</b>(3)<b>-</b> <br/> compare this user to another</p>
 <h2>Properties API Overview</h2>
<p><b>semanage_user_get_name</b>(3)<b>-</b> <br/> return the name of this user</p>

<p><b>semanage_user_set_name</b>(3)<b>-</b> <br/> set the name of this user</p>

<p><b>semanage_user_get_prefix</b>(3)<b>-</b> <br/> return the labeling prefix for this user, used to control the contexts of user directories</p>

<p><b>semanage_user_set_prefix</b>(3)<b>-</b> <br/> set the labeling prefix for this user</p>

<p><b>semanage_user_get_mlslevel</b>(3)<b>-</b> <br/> return the default MLS level, which is assigned to this user at login time</p>

<p><b>semanage_user_set_mlslevel</b>(3)<b>-</b> <br/> set the default MLS level</p>

<p><b>semanage_user_get_mlsrange</b>(3)<b>-</b> <br/> return the range of valid MLS sensitivities and categories for this user</p>

<p><b>semanage_user_set_mlsrange</b>(3)<b>-</b> <br/> set the range of valid MLS sensitivities and categories for this user</p>

<p><b>semanage_user_add_role</b>(3)<b>-</b> <br/> add a role to the user's list of valid roles</p>

<p><b>semanage_user_del_role</b>(3)<b>-</b> <br/> remove a role from the user's list of valid roles</p>

<p><b>semanage_user_has_role</b>(3)<b>-</b> <br/> check if a role is valid for this user</p>

<p><b>semanage_user_get_num_roles</b>(3)<b>-</b> <br/> return the number of valid roles for this user</p>

<p><b>semanage_user_get_roles</b>(3)<b>-</b> <br/> return an array containing the roles for this user</p>

<p><b>semanage_user_set_roles</b>(3)<b>-</b> set the roles for this user</p>
 <h2>Record Store API Overview</h2>
<p><b>semanage_user_modify_local</b>(3)<b>-</b> <br/> add or update a user in the local store</p>

<p><b>semanage_user_del_local</b>(3)<b>-</b> <br/> delete a user from the local store</p>

<p><b>semanage_user_exists</b>(3)<b>-</b> <br/> check if a user is defined in the persistent policy</p>

<p><b>semanage_user_exists_local</b>(3)<b>-</b> <br/> check if a user is defined in the local store</p>

<p><b>semanage_user_query</b>(3)<b>-</b> <br/> query a user in the persistent policy</p>

<p><b>semanage_user_query_local</b>(3)<b>-</b> <br/> query a user in the local store</p>

<p><b>semanage_user_count</b>(3)<b>-</b> <br/> count the number of users defined in the persistent policy</p>

<p><b>semanage_user_count_local</b>(3)<b>-</b> <br/> count the number of users defined in the local store</p>

<p><b>semanage_user_iterate</b>(3)<b>-</b> <br/> execute a callback for each user in the persistent policy</p>

<p><b>semanage_user_iterate_local</b>(3)<b>-</b> <br/> execute a callback for each user in the local store</p>

<p><b>semanage_user_list</b>(3)<b>-</b> <br/> return an array containing all users in the persistent policy</p>

<p><b>semanage_user_list_local</b>(3)<b>-</b> <br/> return an array containing all users in the local store</p>
