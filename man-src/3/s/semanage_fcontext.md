---
title: "semanage_fcontext(3)"
name: "semanage_fcontext"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_fcontext/"
description: "semanage_fcontext – SELinux File Context Management API"
---

<p>semanage_fcontext – SELinux File Context Management API</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semanage/fcontext_record.h&gt;
#include &lt;semanage/fcontexts_policy.h&gt;
#include &lt;semanage/fcontexts_local.h&gt;</code></pre><p>This object contains properties associated with a SELinux file context specification</p><p>For details on a specific function, see its manual page.</p><h2>Record API Overview</h2>
<p><b>semanage_fcontext_create</b>(3)<b>-</b> <br/> create a file context spec</p>

<p><b>semanage_fcontext_free</b>(3)<b>-</b> <br/> release resources for this file context spec</p>

<p><b>semanage_fcontext_key_create</b>(3)<b>-</b> <br/> create a key, which can be used to identify a file context spec</p>

<p><b>semanage_fcontext_key_free</b>(3)<b>-</b> <br/> release resources for this file context spec key</p>

<p><b>semanage_fcontext_key_extract</b>(3)<b>-</b> <br/> create a key matching this file context spec</p>

<p><b>semanage_fcontext_clone</b>(3)<b>-</b> <br/> create an identical file context spec (deep-copy clone)</p>

<p><b>semanage_fcontext_compare</b>(3)<b>-</b> <br/> compare this file context spec to the provided key</p>

<p><b>semanage_fcontext_compare2</b>(3)<b>-</b> <br/> compare this file context spec to another</p>

 <h2>Properties API Overview</h2>
<p><b>semanage_fcontext_get_expr</b>(3)<b>-</b> <br/> return the regular expression for this file context spec</p>

<p><b>semanage_fcontext_set_expr</b>(3)<b>-</b> <br/> set the regular expression for this file context spec</p>

<p><b>semanage_fcontext_get_type</b>(3)<b>-</b> <br/> return the file type for this file context spec</p>

<p><b>semanage_fcontext_get_type_str</b>(3)<b>-</b> <br/> return a string representation for this file context spec type</p>

<p><b>semanage_fcontext_set_type</b>(3)<b>-</b> <br/> set the file type for this file context spec</p>

<p><b>semanage_fcontext_get_con</b>(3)<b>-</b> <br/> return the SELinux context for this file context spec</p>

<p><b>semanage_fcontext_set_expr</b>(3)<b>-</b> <br/> set the SELinux context for this file context spec</p>

 <h2>Record Store API Overview</h2>
<p><b>semanage_fcontext_modify_local</b>(3)<b>-</b> <br/> add or update a file context spec in the local store</p>

<p><b>semanage_fcontext_del_local</b>(3)<b>-</b> <br/> delete a file context spec from the local store</p>

<p><b>semanage_fcontext_exists</b>(3)<b>-</b> <br/> check if a file context spec is defined in the persistent policy</p>

<p><b>semanage_fcontext_exists_local</b>(3)<b>-</b> <br/> check if a file context spec is defined in the local store</p>

<p><b>semanage_fcontext_query</b>(3)<b>-</b> <br/> query a file context spec in the persistent policy</p>

<p><b>semanage_fcontext_query_local</b>(3)<b>-</b> <br/> query a file context spec in the local store</p>

<p><b>semanage_fcontext_count</b>(3)<b>-</b> <br/> count the number of file context specs defined in the persistent policy</p>

<p><b>semanage_fcontext_count_local</b>(3)<b>-</b> <br/> count the number of file context specs defined in the local store</p>

<p><b>semanage_fcontext_iterate</b>(3)<b>-</b> <br/> execute a callback for each file context spec in the persistent policy</p>

<p><b>semanage_fcontext_iterate_local</b>(3)<b>-</b> <br/> execute a callback for each file context spec in the local store</p>

<p><b>semanage_fcontext_list</b>(3)<b>-</b> <br/> return an array containing all file context specs in the persistent policy</p>

<p><b>semanage_fcontext_list_local</b>(3)<b>-</b> <br/> return an array containing all file context specs in the local store</p>
