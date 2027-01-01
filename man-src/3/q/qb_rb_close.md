---
title: "qb_rb_close(3)"
name: "qb_rb_close"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_rb_close/"
description: "qb_rb_close – Dereference the ringbuffer and, if we are the last user, destroy it."
---

<p>qb_rb_close – Dereference the ringbuffer and, if we are the last user, destroy it.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbrb.h&gt;
void qb_rb_close(
    qb_ringbuffer_t   *rb   /* ringbuffer instance */
);</code></pre><h2>PARAMS</h2>
<p><b>rb </b><i>ringbuffer instance </i></p> <h2>DESCRIPTION</h2>
<p>All files, mmaped memory, semaphores and locks will be destroyed.</p> <h2>SEE ALSO</h2>
<p><i>qb_rb_refcount_get</i>(3), <i>qb_rb_chmod</i>(3), <i>qb_rb_chown</i>(3), <i>qb_rb_open</i>(3), <i>qb_rb_write_to_file</i>(3), <i>qb_rb_create_from_file</i>(3), <i>qb_rb_chunks_used</i>(3), <i>qb_rb_chunk_reclaim</i>(3), <i>qb_rb_space_used</i>(3), <i>qb_rb_chunk_write</i>(3), <i>qb_rb_shared_user_data_get</i>(3), <i>qb_rb_chunk_commit</i>(3), <i>qb_rb_chunk_peek</i>(3), <i>qb_rb_space_free</i>(3), <i>qb_rb_name_get</i>(3), <i>qb_rb_chunk_alloc</i>(3), <i>qb_rb_chunk_read</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
