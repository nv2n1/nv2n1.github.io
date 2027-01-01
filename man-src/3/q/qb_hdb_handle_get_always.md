---
title: "qb_hdb_handle_get_always(3)"
name: "qb_hdb_handle_get_always"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_hdb_handle_get_always/"
description: "qb_hdb_handle_get_always – Get the instance associated with this handle and increase it's refcount."
---

<p>qb_hdb_handle_get_always – Get the instance associated with this handle and increase it's refcount.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbhdb.h&gt;
int32_t qb_hdb_handle_get_always(
    struct qb_hdb   *hdb,        /* the database instance */
    qb_handle_t      handle_in,  /* the handle */
    void           **instance    /* (out) pointer to the desired object. */
);</code></pre><h2>PARAMS</h2>
<p><b>hdb </b><i>the database instance </i></p>
<p><b>handle_in </b><i>the handle </i></p>
<p><b>instance </b><i>(out) pointer to the desired object. </i></p>  <h2>STRUCTURES</h2>
<pre><b></b>
<b>struct qb_hdb {</b>
<b></b>
<b></b>
<b>    </b><b>uint32_t    </b><b></b><i>handle_count</i><b>;</b>
<b></b><b></b>
<b>    </b><b>qb_array_t  </b><b></b><i>handles</i><b>;</b>
<b></b><b></b>
<b>    </b><b>uint32_t    </b><b></b><i>iterator</i><b>;</b>
<b></b><b></b>
<b>    </b><b>void      (*</b><b></b><i>destructor)(void *)</i><b>;</b>
<b></b><b></b>
<b>    </b><b>uint32_t    </b><b></b><i>first_run</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>(0 == ok, -errno failure)</p> <h2>NOTE</h2>
<p>This is currently an alias to <i>qb_hdb_handle_get</i>.</p> <h2>SEE ALSO</h2>
<p><i>qb_hdb_handle_get</i>(3), <i>qb_hdb_iterator_reset</i>(3), <i>qb_hdb_handle_create</i>(3), <i>qb_hdb_handle_destroy</i>(3), <i>qb_hdb_handle_refcount_get</i>(3), <i>qb_hdb_iterator_next</i>(3), <i>qb_hdb_nocheck_convert</i>(3), <i>qb_hdb_create</i>(3), <i>qb_hdb_destroy</i>(3), <i>qb_hdb_base_convert</i>(3), <i>qb_hdb_handle_put</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
