---
title: "qb_rb_open(3)"
name: "qb_rb_open"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_rb_open/"
description: "qb_rb_open – Create the ring buffer with the given type."
---

<p>qb_rb_open – Create the ring buffer with the given type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbrb.h&gt;
qb_ringbuffer_t * qb_rb_open(
    const char   *name,                   /* the unique name of this ringbuffer. */
    size_t        size,                   /* the requested size. */
    uint32_t      flags,                  /* or'ed flags */
    size_t        shared_user_data_size   /* size for a shared data area. */
);</code></pre><h2>PARAMS</h2>
<p><b>name </b><i>the unique name of this ringbuffer. </i></p>
<p><b>size </b><i>the requested size. </i></p>
<p><b>flags </b><i>or'ed flags </i></p>
<p><b>shared_user_data_size </b><i>size for a shared data area. </i></p> <h2>DESCRIPTION</h2>
<p>This creates allocates a ring buffer in shared memory.</p> <h2>RETURN VALUE</h2>
<p>a new ring buffer or NULL if there was a problem.</p> <h2>NOTE</h2>
<p>the actual size will be rounded up to the next page size.</p> <h2>SEE ALSO</h2>
<p><i>qb_rb_close</i>(3), <i>qb_rb_refcount_get</i>(3), <i>qb_rb_chmod</i>(3), <i>qb_rb_chown</i>(3), <i>qb_rb_write_to_file</i>(3), <i>qb_rb_create_from_file</i>(3), <i>qb_rb_chunks_used</i>(3), <i>qb_rb_chunk_reclaim</i>(3), <i>qb_rb_space_used</i>(3), <i>qb_rb_chunk_write</i>(3), <i>qb_rb_shared_user_data_get</i>(3), <i>qb_rb_chunk_commit</i>(3), <i>qb_rb_chunk_peek</i>(3), <i>qb_rb_space_free</i>(3), <i>qb_rb_name_get</i>(3), <i>qb_rb_chunk_alloc</i>(3), <i>qb_rb_chunk_read</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
