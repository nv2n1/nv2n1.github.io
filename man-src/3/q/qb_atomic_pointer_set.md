---
title: "qb_atomic_pointer_set(3)"
name: "qb_atomic_pointer_set"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_atomic_pointer_set/"
description: "qb_atomic_pointer_set – Sets the value of the pointer pointed to by atomic."
---

<p>qb_atomic_pointer_set – Sets the value of the pointer pointed to by atomic.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbatomic.h&gt;
void qb_atomic_pointer_set(
    volatile void *QB_GNUC_MAY_ALIAS   *atomic,  /* a pointer to a void* */
    void                               *newval   /* the new value */
);</code></pre><h2>PARAMS</h2>
<p><b>atomic </b><i>a pointer to a void* </i></p>
<p><b>newval </b><i>the new value </i></p> <h2>DESCRIPTION</h2>
<p>Also acts as a memory barrier.</p> <h2>SEE ALSO</h2>
<p><i>qb_atomic_int_set</i>(3), <i>qb_atomic_int_compare_and_exchange</i>(3), <i>qb_atomic_int_get</i>(3), <i>qb_atomic_int_add</i>(3), <i>qb_atomic_init</i>(3), <i>qb_atomic_pointer_get</i>(3), <i>qb_atomic_int_exchange_and_add</i>(3), <i>qb_atomic_pointer_compare_and_exchange</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Sebastian Wilhelmi</p>
