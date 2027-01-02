---
title: "iscsi_context_free(3)"
name: "iscsi_context_free"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_context_free/"
description: "iscsi_context_free – Release the memory of struct iscsi_context."
---

<p>iscsi_context_free – Release the memory of struct iscsi_context.</p> <h2>SYNOPSIS</h2>
<pre><code>void iscsi_context_free (struct iscsi_context *ctx);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctx</dt> 
<dd>Pointer of 'struct iscsi_context'.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Release the memory of struct iscsi_context, but the userdata memory defined via <b>iscsi_context_userdata_set</b> will not be touched.</p> <h2>RETURN</h2>
<p>void</p>
