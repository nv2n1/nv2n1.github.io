---
title: "qb_rb_chmod(3)"
name: "qb_rb_chmod"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_rb_chmod/"
description: "qb_rb_chmod – Like 'chmod', it changes the mode of the ringbuffer's resources."
---

<p>qb_rb_chmod – Like 'chmod', it changes the mode of the ringbuffer's resources.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbrb.h&gt;
int32_t qb_rb_chmod(
    qb_ringbuffer_t   *rb,    /* ringbuffer instance */
    mode_t             mode   /* mode to change to */
);</code></pre><h2>PARAMS</h2>
<p><b>rb </b><i>ringbuffer instance </i></p>
<p><b>mode </b><i>mode to change to </i></p>  <h2>RETURN VALUE</h2>
<p><b>0 </b>== ok</p>
<p><b>-errno </b>for error</p> <h2>SEE ALSO</h2>
<p><i>qb_rb_close</i>(3), <i>qb_rb_refcount_get</i>(3), <i>qb_rb_chown</i>(3), <i>qb_rb_open</i>(3), <i>qb_rb_write_to_file</i>(3), <i>qb_rb_create_from_file</i>(3), <i>qb_rb_chunks_used</i>(3), <i>qb_rb_chunk_reclaim</i>(3), <i>qb_rb_space_used</i>(3), <i>qb_rb_chunk_write</i>(3), <i>qb_rb_shared_user_data_get</i>(3), <i>qb_rb_chunk_commit</i>(3), <i>qb_rb_chunk_peek</i>(3), <i>qb_rb_space_free</i>(3), <i>qb_rb_name_get</i>(3), <i>qb_rb_chunk_alloc</i>(3), <i>qb_rb_chunk_read</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
