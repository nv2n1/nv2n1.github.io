---
title: "qb_rb_create_from_file(3)"
name: "qb_rb_create_from_file"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_rb_create_from_file/"
description: "qb_rb_create_from_file – Load the saved ring buffer from file into temporary memory."
---

<p>qb_rb_create_from_file – Load the saved ring buffer from file into temporary memory.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbrb.h&gt;
qb_ringbuffer_t * qb_rb_create_from_file(
    int32_t   fd,     /* file with saved ringbuffer data. */
    uint32_t  flags   /* same flags as passed into qb_rb_open()*/
);</code></pre><h2>PARAMS</h2>
<p><b>fd </b><i>file with saved ringbuffer data. </i></p>
<p><b>flags </b><i>same flags as passed into </i><i>qb_rb_open()</i><i></i></p>  <h2>RETURN VALUE</h2>
<p>new ringbuffer instance</p> <h2>SEE ALSO</h2>
<p><i>qb_rb_close</i>(3), <i>qb_rb_refcount_get</i>(3), <i>qb_rb_chmod</i>(3), <i>qb_rb_chown</i>(3), <i>qb_rb_open</i>(3), <i>qb_rb_write_to_file</i>(3), <i>qb_rb_chunks_used</i>(3), <i>qb_rb_chunk_reclaim</i>(3), <i>qb_rb_space_used</i>(3), <i>qb_rb_chunk_write</i>(3), <i>qb_rb_shared_user_data_get</i>(3), <i>qb_rb_chunk_commit</i>(3), <i>qb_rb_chunk_peek</i>(3), <i>qb_rb_space_free</i>(3), <i>qb_rb_name_get</i>(3), <i>qb_rb_chunk_alloc</i>(3), <i>qb_rb_chunk_read</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
