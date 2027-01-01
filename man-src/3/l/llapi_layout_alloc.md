---
title: "llapi_layout_alloc(3)"
name: "llapi_layout_alloc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_alloc/"
description: "llapi_layout_alloc, llapi_layout_free – allocate and destroy struct llapi_layout objects."
---

<p>llapi_layout_alloc, llapi_layout_free – allocate and destroy struct llapi_layout objects.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
struct llapi_layout *llapi_layout_alloc(void);
void llapi_layout_free(struct llapi_layout *layout);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_layout_alloc()</b> returns a pointer to a newly-allocated <b>struct llapi_layout</b>. The <b>struct llapi_layout</b> is an opaque entity containing the layout information for a file in a Lustre filesystem. Its internal structure should not be directly accessed by an application. It may be used in subsequent calls to the functions referenced in the <b>llapi_layout</b>(7) manual page to modify layout attributes and create files with the given layout.</p>
<p>The returned <b>struct llapi_layout</b> object is initialized with default attribute values that will affect the standard Lustre behavior for assigning layouts to newly-created files. These values may be modified using the group of functions in <b>struct llapi_layout</b> API whose names end with <b>_set</b>. The pointer should be freed with <b>llapi_layout_free()</b> when it is no longer needed.</p>
<p><b>llapi_layout_free()</b> frees the memory associated with <i>layout</i>.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_layout_alloc()</b> returns a valid pointer on success or <b>NULL</b> on failure with <b>errno</b> set to an approporiate error code.</p>
<p><b>llapi_layout_free()</b> returns no value.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient storage space is available.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_alloc()</b> and <b>llapi_layout_free()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.7.0.</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_file_create</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
