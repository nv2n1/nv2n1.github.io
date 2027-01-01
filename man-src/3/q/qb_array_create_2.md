---
title: "qb_array_create_2(3)"
name: "qb_array_create_2"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_array_create_2/"
description: "qb_array_create_2 – Create an array with fixed sized elements."
---

<p>qb_array_create_2 – Create an array with fixed sized elements.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbarray.h&gt;
qb_array_t * qb_array_create_2(
    size_t  max_elements,       /* initial max elements */
    size_t  element_size,       /* size of each element */
    size_t  autogrow_elements   /* the number of elements to grow automatically by. */
);</code></pre><h2>PARAMS</h2>
<p><b>max_elements </b><i>initial max elements </i></p>
<p><b>element_size </b><i>size of each element </i></p>
<p><b>autogrow_elements </b><i>the number of elements to grow automatically by. </i></p>  <h2>RETURN VALUE</h2>
<p>array instance</p> <h2>SEE ALSO</h2>
<p><i>qb_array_elems_per_bin_get</i>(3), <i>qb_array_new_bin_cb_set</i>(3), <i>qb_array_create</i>(3), <i>qb_array_grow</i>(3), <i>qb_array_num_bins_get</i>(3), <i>qb_array_index</i>(3), <i>qb_array_free</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
