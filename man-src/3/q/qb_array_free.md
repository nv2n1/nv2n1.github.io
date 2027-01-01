---
title: "qb_array_free(3)"
name: "qb_array_free"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_array_free/"
description: "qb_array_free – Free all the memory used by the array."
---

<p>qb_array_free – Free all the memory used by the array.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbarray.h&gt;
void qb_array_free(
    qb_array_t   *a   /* array instance */
);</code></pre><h2>PARAMS</h2>
<p><b>a </b><i>array instance </i></p>  <h2>SEE ALSO</h2>
<p><i>qb_array_elems_per_bin_get</i>(3), <i>qb_array_new_bin_cb_set</i>(3), <i>qb_array_create</i>(3), <i>qb_array_grow</i>(3), <i>qb_array_num_bins_get</i>(3), <i>qb_array_index</i>(3), <i>qb_array_create_2</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
