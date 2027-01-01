---
title: "qb_rb_chunk_peek(3)"
name: "qb_rb_chunk_peek"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_rb_chunk_peek/"
description: "qb_rb_chunk_peek – Read (without reclaiming) the last chunk."
---

<p>qb_rb_chunk_peek – Read (without reclaiming) the last chunk.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbrb.h&gt;
ssize_t qb_rb_chunk_peek(
    qb_ringbuffer_t   *rb,          /* ringbuffer instance */
    /*
     * (out) a pointer to the next chunk to read (not copied).
     */
    void             **data_out,
    int32_t            ms_timeout   /* (in) time to wait for new data.*/
);</code></pre><h2>PARAMS</h2>
<p><b>rb </b><i>ringbuffer instance </i></p>
<p><b>data_out </b><i>(out) a pointer to the next chunk to read (not copied). </i></p>
<p><b>ms_timeout </b><i>(in) time to wait for new data.</i></p> <h2>DESCRIPTION</h2>
<p>This function is a way of accessing the next chunk without a memcpy(). You can read the chunk data in place.</p> <h2>RETURN VALUE</h2>
<p>the size of the chunk (0 if buffer empty).</p> <h2>NOTE</h2>
<p>This function will not &quot;pop&quot; the chunk, you will need to call <i>qb_rb_chunk_reclaim()</i>.</p> <h2>SEE ALSO</h2>
<p><i>qb_rb_close</i>(3), <i>qb_rb_refcount_get</i>(3), <i>qb_rb_chmod</i>(3), <i>qb_rb_chown</i>(3), <i>qb_rb_open</i>(3), <i>qb_rb_write_to_file</i>(3), <i>qb_rb_create_from_file</i>(3), <i>qb_rb_chunks_used</i>(3), <i>qb_rb_chunk_reclaim</i>(3), <i>qb_rb_space_used</i>(3), <i>qb_rb_chunk_write</i>(3), <i>qb_rb_shared_user_data_get</i>(3), <i>qb_rb_chunk_commit</i>(3), <i>qb_rb_space_free</i>(3), <i>qb_rb_name_get</i>(3), <i>qb_rb_chunk_alloc</i>(3), <i>qb_rb_chunk_read</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
