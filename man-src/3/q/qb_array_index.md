---
title: "qb_array_index(3)"
name: "qb_array_index"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_array_index/"
description: "qb_array_index – Get an element at a particular index."
---

<p>qb_array_index – Get an element at a particular index.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbarray.h&gt;
int32_t qb_array_index(
    qb_array_t   *a,            /* array instance */
    /*
     * the index, valid in [0, QB_ARRAY_MAX_ELEMENTS) range
     */
    int32_t       idx,
    void        **element_out   /* the pointer to the element data */
);</code></pre><h2>PARAMS</h2>
<p><b>a </b><i>array instance </i></p>
<p><b>idx </b><i>the index, valid in [0, </i><b>QB_ARRAY_MAX_ELEMENTS</b><i>) range </i><b></b></p>
<p><b>element_out </b><i>the pointer to the element data </i></p>  <h2>RETURN VALUE</h2>
<p>(0 == success, else -errno)</p> <h2>SEE ALSO</h2>
<p><i>qb_array_elems_per_bin_get</i>(3), <i>qb_array_new_bin_cb_set</i>(3), <i>qb_array_create</i>(3), <i>qb_array_grow</i>(3), <i>qb_array_num_bins_get</i>(3), <i>qb_array_create_2</i>(3), <i>qb_array_free</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
