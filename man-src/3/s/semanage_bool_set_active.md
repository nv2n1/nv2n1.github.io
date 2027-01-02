---
title: "semanage_bool_set_active(3)"
name: "semanage_bool_set_active"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_bool_set_active/"
description: "semanage_bool_set_active – update an existing SELinux boolean in the currently active policy"
---

<p>semanage_bool_set_active – update an existing SELinux boolean in the currently active policy</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semanage/booleans_active.h&gt;
extern int semanage_bool_set_active (
semanage_handle_t *handle,
const semanage_bool_key_t *key,
const semanage_bool_t *data);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>Behavior:</b></dt> 
<dd>The set function will fail if no matching key is found in the local store. Otherwise, the provided object will replace the current one. When <b>semanage_commit</b>(3) is invoked, changes will be written permanently into the local store, and will be loaded into policy. Validity of the object being added is checked at commit time.  </dd> 
<dt><b>Parameters:</b></dt> 
<dd>The <i>handle</i> is used to track persistent state across semanage calls, and for error reporting. The <i>key</i> identifies the <i>data</i> object, which will be written into the store. The key are data are properties of the caller, and are not stored or modified internally.  </dd> 
<dt><b>Requirements:</b></dt> 
<dd>This function requires an semanage connection to be established (see <b>semanage_connect</b>(3) ), and must be executed in a transaction (see <b>semanage_begin_transaction</b>(3) ).  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>In case of failure, -1 is returned, and the semanage error callback is invoked, describing the error. Otherwise 0 is returned.</p>
 <h2>SEE ALSO</h2>
<p><b>semanage_handle_create</b>(3), <b>semanage_begin_transaction</b>(3), <b>semanage_connect</b>(3), <b>semanage_commit</b>(3). </p>
