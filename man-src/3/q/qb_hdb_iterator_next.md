---
title: "qb_hdb_iterator_next(3)"
name: "qb_hdb_iterator_next"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_hdb_iterator_next/"
description: "qb_hdb_iterator_next – Get the next object and increament it's refcount."
---

<p>qb_hdb_iterator_next – Get the next object and increament it's refcount.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbhdb.h&gt;
int32_t qb_hdb_iterator_next(
    struct qb_hdb   *hdb,       /* the database instance */
    void           **instance,  /* (out) pointer to the desired object. */
    qb_handle_t     *handle     /* (out) the handle */
);</code></pre><h2>PARAMS</h2>
<p><b>hdb </b><i>the database instance </i></p>
<p><b>instance </b><i>(out) pointer to the desired object. </i></p>
<p><b>handle </b><i>(out) the handle </i></p> <h2>DESCRIPTION</h2>
<p>Remember to call <i>qb_hdb_handle_put()</i></p> <h2>STRUCTURES</h2>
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
<p>(0 == ok, -errno failure)</p> <h2>SEE ALSO</h2>
<p><i>qb_hdb_handle_get</i>(3), <i>qb_hdb_iterator_reset</i>(3), <i>qb_hdb_handle_create</i>(3), <i>qb_hdb_handle_destroy</i>(3), <i>qb_hdb_handle_refcount_get</i>(3), <i>qb_hdb_nocheck_convert</i>(3), <i>qb_hdb_create</i>(3), <i>qb_hdb_destroy</i>(3), <i>qb_hdb_base_convert</i>(3), <i>qb_hdb_handle_get_always</i>(3), <i>qb_hdb_handle_put</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
