---
title: "qb_array_grow(3)"
name: "qb_array_grow"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_array_grow/"
description: "qb_array_grow – Grow the array."
---

<p>qb_array_grow – Grow the array.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbarray.h&gt;
int32_t qb_array_grow(
    qb_array_t   *a,             /* array instance */
    size_t        max_elements   /* the new maximum size of the array */
);</code></pre><h2>PARAMS</h2>
<p><b>a </b><i>array instance </i></p>
<p><b>max_elements </b><i>the new maximum size of the array </i></p>  <h2>RETURN VALUE</h2>
<p>(0 == success, else -errno)</p> <h2>SEE ALSO</h2>
<p><i>qb_array_elems_per_bin_get</i>(3), <i>qb_array_new_bin_cb_set</i>(3), <i>qb_array_create</i>(3), <i>qb_array_num_bins_get</i>(3), <i>qb_array_index</i>(3), <i>qb_array_create_2</i>(3), <i>qb_array_free</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
