---
title: "qb_array_new_bin_cb_set(3)"
name: "qb_array_new_bin_cb_set"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_array_new_bin_cb_set/"
description: "qb_array_new_bin_cb_set – Get a callback when a new bin is allocated."
---

<p>qb_array_new_bin_cb_set – Get a callback when a new bin is allocated.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbarray.h&gt;
int32_t qb_array_new_bin_cb_set(
    qb_array_t             *a,
    qb_array_new_bin_cb_fn  fn
);</code></pre> <h2>SEE ALSO</h2>
<p><i>qb_array_elems_per_bin_get</i>(3), <i>qb_array_create</i>(3), <i>qb_array_grow</i>(3), <i>qb_array_num_bins_get</i>(3), <i>qb_array_index</i>(3), <i>qb_array_create_2</i>(3), <i>qb_array_free</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
