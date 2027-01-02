---
title: "iscsi_context_userdata_get(3)"
name: "iscsi_context_userdata_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_context_userdata_get/"
description: "iscsi_context_userdata_get – Get user data pointer."
---

<p>iscsi_context_userdata_get – Get user data pointer.</p> <h2>SYNOPSIS</h2>
<pre><code>void * iscsi_context_userdata_get (struct iscsi_context *ctx);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctx</dt> 
<dd>Pointer of 'struct iscsi_context'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve user data pointer from 'struct iscsi_context'.</p> <h2>RETURN</h2>
<p>void *. Pointer of user defined data.</p>
