---
title: "qb_atomic_pointer_get(3)"
name: "qb_atomic_pointer_get"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_atomic_pointer_get/"
description: "qb_atomic_pointer_get – Reads the value of the pointer pointed to by atomic."
---

<p>qb_atomic_pointer_get – Reads the value of the pointer pointed to by atomic.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbatomic.h&gt;
void * qb_atomic_pointer_get(
    volatile void *QB_GNUC_MAY_ALIAS   *atomic   /* a pointer to a void*. */
);</code></pre><h2>PARAMS</h2>
<p><b>atomic </b><i>a pointer to a void*. </i></p> <h2>DESCRIPTION</h2>
<p>Also acts as a memory barrier.</p> <h2>RETURN VALUE</h2>
<p>the value to add to atomic.</p> <h2>SEE ALSO</h2>
<p><i>qb_atomic_int_set</i>(3), <i>qb_atomic_int_compare_and_exchange</i>(3), <i>qb_atomic_int_get</i>(3), <i>qb_atomic_int_add</i>(3), <i>qb_atomic_init</i>(3), <i>qb_atomic_int_exchange_and_add</i>(3), <i>qb_atomic_pointer_compare_and_exchange</i>(3), <i>qb_atomic_pointer_set</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Sebastian Wilhelmi</p>
