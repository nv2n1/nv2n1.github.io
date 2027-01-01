---
title: "qb_rb_write_to_file(3)"
name: "qb_rb_write_to_file"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_rb_write_to_file/"
description: "qb_rb_write_to_file – Write the contents of the Ring Buffer to file."
---

<p>qb_rb_write_to_file – Write the contents of the Ring Buffer to file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbrb.h&gt;
ssize_t qb_rb_write_to_file(
    qb_ringbuffer_t   *rb,  /* ringbuffer instance */
    int32_t            fd   /* open file to write the ringbuffer data to. */
);</code></pre><h2>PARAMS</h2>
<p><b>rb </b><i>ringbuffer instance </i></p>
<p><b>fd </b><i>open file to write the ringbuffer data to. </i></p>  <h2>SEE ALSO</h2>
<p><i>qb_rb_close</i>(3), <i>qb_rb_refcount_get</i>(3), <i>qb_rb_chmod</i>(3), <i>qb_rb_chown</i>(3), <i>qb_rb_open</i>(3), <i>qb_rb_create_from_file</i>(3), <i>qb_rb_chunks_used</i>(3), <i>qb_rb_chunk_reclaim</i>(3), <i>qb_rb_space_used</i>(3), <i>qb_rb_chunk_write</i>(3), <i>qb_rb_shared_user_data_get</i>(3), <i>qb_rb_chunk_commit</i>(3), <i>qb_rb_chunk_peek</i>(3), <i>qb_rb_space_free</i>(3), <i>qb_rb_name_get</i>(3), <i>qb_rb_chunk_alloc</i>(3), <i>qb_rb_chunk_read</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
