---

title: "bson_context_new(3)"
name: "bson_context_new"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_context_new/"
description: "bson_context_new – Creates a new bson_context_t."
---

<pre><code>bson_context_t *
bson_context_new (bson_context_flags_t flags);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>flags</b>: A bson_context_flags_t.</dd>
</dl><p>The following <b>flags</b> may be used: * <b>BSON_CONTEXT_NONE</b> meaning creating ObjectIDs with this context is not a thread-safe operation. * <b>BSON_CONTEXT_DISABLE_PID_CACHE</b> meaning creating ObjectIDs will also check if the process has changed by calling <b>getpid()</b> on every ObjectID generation.</p>
<p>The following flags are deprecated and have no effect:</p> <ul> <li><b>BSON_CONTEXT_DISABLE_HOST_CACHE</b></li> <li><b>BSON_CONTEXT_THREAD_SAFE</b></li> <li><b>BSON_CONTEXT_USE_TASK_ID</b></li>
</ul><h2>DESCRIPTION</h2>
<p>Creates a new bson_context_t. This is rarely needed as bson_context_get_default() serves most use-cases.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_context_t that should be freed with bson_context_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
