---
title: "semanage_fcontext_modify_local(3)"
name: "semanage_fcontext_modify_local"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_fcontext_modify_local/"
description: "semanage_modify – SELinux Management API"
---

<p>semanage_modify – SELinux Management API</p>
 <h2>SYNOPSIS</h2>
<p>The following modify function is supported for any semanage record. Replace the function and object name as necessary.</p><pre><code>extern int MODIFY_FUNCTION (
semanage_handle_t *handle,
const semanage_OBJECT_key_t *key,
const semanage_OBJECT_t *data);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>Behavior:</b></dt> 
<dd>If a matching key is found in the local store, the provided object will replace the current one. Otherwise, it will be added to the store. When <b>semanage_commit</b>(3) is invoked, changes will be permanently written into the local store, and then loaded into policy. Validity of the object being added is checked at commit time. Adding new objects with respect to policy is allowed, except in the case of booleans. Attempt to add new booleans with respect to policy will fail at commit time.  </dd> 
<dt><b>Parameters:</b></dt> 
<dd>The <i>handle</i> is used to track persistent state across semanage calls, and for error reporting. The <i>key</i> identifies the <i>data</i> object, which will be written into the store. The key are data are properties of the caller, and are not stored or modified internally.  </dd> 
<dt><b>Requirements:</b></dt> 
<dd>This function requires an semanage connection to be established (see <b>semanage_connect</b>(3) ), and must be executed in a transaction (see <b>semanage_begin_transaction</b>(3) ).  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>In case of failure, -1 is returned, and the semanage error callback is invoked, describing the error. Otherwise 0 is returned.</p>
 <h2>SEE ALSO</h2>
<p><b>semanage_handle_create</b>(3), <b>semanage_begin_transaction</b>(3), <b>semanage_connect</b>(3), <b>semanage_commit</b>(3). </p>
