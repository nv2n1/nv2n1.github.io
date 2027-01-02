---
title: "semanage_fcontext_query_local(3)"
name: "semanage_fcontext_query_local"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_fcontext_query_local/"
description: "semanage_query – SELinux Management API"
---

<p>semanage_query – SELinux Management API</p>
 <h2>SYNOPSIS</h2>
<p>The following query function is supported for any semanage record. Replace the function and object name as necessary.</p><pre><code>extern int QUERY_FUNCTION (
semanage_handle_t *handle,
const semanage_OBJECT_key_t *key,
semanage_OBJECT_t **response);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>Behavior:</b></dt> 
<dd>The query function will fail if a matching key is not found. Otherwise, the corresponding object is returned.  </dd> 
<dt><b>Parameters:</b></dt> 
<dd>The <i>handle</i> is used to track persistent state across semanage calls, and for error reporting. The <i>key</i> identifies the object being queried, which will be stored in the address pointed by <i>response</i> The key is a property of the caller, and will not be stored or modified internally. The object returned becomes a property of the caller, and must be freed with <b>semanage_OBJECT_free.</b>  </dd> 
<dt><b>Requirements:</b></dt> 
<dd>This function requires an semanage connection to be established (see <b>semanage_connect</b>(3) )  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>In case of failure, -1 is returned, and the semanage error callback is invoked, describing the error. Otherwise a non-negative integer is returned (a commit number). The same number will be returned by all other semanage object read calls until the next commit.</p>
 <h2>SEE ALSO</h2>
<p><b>semanage_handle_create</b>(3), <b>semanage_connect</b>(3), </p>
