---
title: "iscsi_context_userdata_set(3)"
name: "iscsi_context_userdata_set"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_context_userdata_set/"
description: "iscsi_context_userdata_set – Set user data pointer."
---

<p>iscsi_context_userdata_set – Set user data pointer.</p> <h2>SYNOPSIS</h2>
<pre><code>void iscsi_context_userdata_set (struct iscsi_context *ctx, void *userdata);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctx</dt> 
<dd>Pointer of 'struct iscsi_context'. If this pointer is NULL, your program will be terminated by assert.</dd> 
<dt>userdata</dt> 
<dd>Pointer of user defined data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Store user data pointer into 'struct iscsi_context'.</p> <h2>RETURN</h2>
<p>void</p>
