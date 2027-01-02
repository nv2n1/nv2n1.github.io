---
title: "semanage_fcontext_del_local(3)"
name: "semanage_fcontext_del_local"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_fcontext_del_local/"
description: "semanage_del – SELinux Management API"
---

<p>semanage_del – SELinux Management API</p>
 <h2>SYNOPSIS</h2>
<p>The following delete function is supported for any semanage record. Replace the function and object name as necessary.</p><pre><code>extern int DELETE_FUNCTION (
semanage_handle_t *handle,
const semanage_OBJECT_key_t *key);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>Behavior:</b></dt> 
<dd>The delete function will remove the object corresponding to the provided key from the local store. If no match is found, no action is taken. Changes will become permanent when <b>semanage_commit</b>(3) is invoked. Additional checks may be performed at that time to ensure the system is left in a valid state.  </dd> 
<dt><b>Parameters:</b></dt> 
<dd>The <i>handle</i> is used to track persistent state across semanage calls, and for error reporting. The <i>key</i> identifies the <i>data</i> object, which will be deleted from the local store. The key is a property of the caller, and will not be stored or modified internally.  </dd> 
<dt><b>Requirements:</b></dt> 
<dd>This function requires an semanage connection to be established (see <b>semanage_connect</b>(3) ), and must be executed in a transaction (see <b>semanage_begin_transaction</b>(3) ).  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>In case of failure, -1 is returned, and the semanage error callback is invoked, describing the error. Otherwise 0 is returned.</p>
 <h2>SEE ALSO</h2>
<p><b>semanage_handle_create</b>(3), <b>semanage_begin_transaction</b>(3), <b>semanage_connect</b>(3), <b>semanage_commit</b>(3). </p>
