---

title: "bson_context_get_default(3)"
name: "bson_context_get_default"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_context_get_default/"
description: "bson_context_get_default – The bson_context_get_default() function shall return the default bson_context_t for the process."
---

<pre><code>bson_context_t *
bson_context_get_default (void);</code></pre><h2>RETURNS</h2>
<p>The <b>bson_context_get_default()</b> function shall return the default bson_context_t for the process. This context is created with the flags <b>BSON_CONTEXT_THREAD_SAFE</b> and <b>BSON_CONTEXT_DISABLE_PID_CACHE</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
