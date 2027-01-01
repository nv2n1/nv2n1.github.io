---
title: "qb_rb_chunk_alloc(3)"
name: "qb_rb_chunk_alloc"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_rb_chunk_alloc/"
description: "qb_rb_chunk_alloc – Allocate space for a chunk of the given size."
---

<p>qb_rb_chunk_alloc – Allocate space for a chunk of the given size.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbrb.h&gt;
void * qb_rb_chunk_alloc(
    qb_ringbuffer_t   *rb,   /* ringbuffer instance */
    size_t             len   /* (in) the size to allocate. */
);</code></pre><h2>PARAMS</h2>
<p><b>rb </b><i>ringbuffer instance </i></p>
<p><b>len </b><i>(in) the size to allocate. </i></p> <h2>DESCRIPTION</h2>
<p>If type == QB_RB_FLAG_OVERWRITE and NULL is returned, memory corruption of the memory file has occurred. The ringbuffer should be destroyed. If type == QB_RB_NORMAL then when there is not enough space it will return NULL.</p> <h2>RETURN VALUE</h2>
<p>pointer to chunk to write to, or NULL (if no space).</p> <h2>SEE ALSO</h2>
<p><i>qb_rb_close</i>(3), <i>qb_rb_refcount_get</i>(3), <i>qb_rb_chmod</i>(3), <i>qb_rb_chown</i>(3), <i>qb_rb_open</i>(3), <i>qb_rb_write_to_file</i>(3), <i>qb_rb_create_from_file</i>(3), <i>qb_rb_chunks_used</i>(3), <i>qb_rb_chunk_reclaim</i>(3), <i>qb_rb_space_used</i>(3), <i>qb_rb_chunk_write</i>(3), <i>qb_rb_shared_user_data_get</i>(3), <i>qb_rb_chunk_commit</i>(3), <i>qb_rb_chunk_peek</i>(3), <i>qb_rb_space_free</i>(3), <i>qb_rb_name_get</i>(3), <i>qb_rb_chunk_read</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
