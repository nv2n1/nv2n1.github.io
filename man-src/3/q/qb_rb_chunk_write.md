---
title: "qb_rb_chunk_write(3)"
name: "qb_rb_chunk_write"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_rb_chunk_write/"
description: "qb_rb_chunk_write – Write a chunk to the ring buffer."
---

<p>qb_rb_chunk_write – Write a chunk to the ring buffer.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbrb.h&gt;
ssize_t qb_rb_chunk_write(
    qb_ringbuffer_t   *rb,    /* ringbuffer instance */
    const void        *data,  /* (in) the data to write */
    size_t             len    /* (in) the size of the chunk. */
);</code></pre><h2>PARAMS</h2>
<p><b>rb </b><i>ringbuffer instance </i></p>
<p><b>data </b><i>(in) the data to write </i></p>
<p><b>len </b><i>(in) the size of the chunk. </i></p> <h2>DESCRIPTION</h2>
<p>This simply calls <i>qb_rb_chunk_alloc()</i> and then <i>qb_rb_chunk_commit()</i>.</p> <h2>RETURN VALUE</h2>
<p>the amount of bytes actually buffered (either len or -1).</p> <h2>SEE ALSO</h2>
<p><i>qb_rb_close</i>(3), <i>qb_rb_refcount_get</i>(3), <i>qb_rb_chmod</i>(3), <i>qb_rb_chown</i>(3), <i>qb_rb_open</i>(3), <i>qb_rb_write_to_file</i>(3), <i>qb_rb_create_from_file</i>(3), <i>qb_rb_chunks_used</i>(3), <i>qb_rb_chunk_reclaim</i>(3), <i>qb_rb_space_used</i>(3), <i>qb_rb_shared_user_data_get</i>(3), <i>qb_rb_chunk_commit</i>(3), <i>qb_rb_chunk_peek</i>(3), <i>qb_rb_space_free</i>(3), <i>qb_rb_name_get</i>(3), <i>qb_rb_chunk_alloc</i>(3), <i>qb_rb_chunk_read</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
