---
title: "qb_atomic_pointer_compare_and_exchange(3)"
name: "qb_atomic_pointer_compare_and_exchange"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_atomic_pointer_compare_and_exchange/"
description: "qb_atomic_pointer_compare_and_exchange – Compares oldval with the pointer pointed to by atomic and if they are equal, atomically exchanges *atomic with newval."
---

<p>qb_atomic_pointer_compare_and_exchange – Compares oldval with the pointer pointed to by atomic and if they are equal, atomically exchanges *atomic with newval.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbatomic.h&gt;
int32_t qb_atomic_pointer_compare_and_exchange(
    volatile void *QB_GNUC_MAY_ALIAS   *atomic,  /* a pointer to a void* */
    void                               *oldval,  /* the assumed old value of *atomic */
    void                               *newval   /* the new value of *atomic*/
);</code></pre><h2>PARAMS</h2>
<p><b>atomic </b><i>a pointer to a void* </i></p>
<p><b>oldval </b><i>the assumed old value of *atomic </i></p>
<p><b>newval </b><i>the new value of *atomic</i></p> <h2>DESCRIPTION</h2>
<p>Also acts as a memory barrier.</p> <h2>RETURN VALUE</h2>
<p>QB_TRUE if atomic was equal oldval, else QB_FALSE.</p> <h2>SEE ALSO</h2>
<p><i>qb_atomic_int_set</i>(3), <i>qb_atomic_int_compare_and_exchange</i>(3), <i>qb_atomic_int_get</i>(3), <i>qb_atomic_int_add</i>(3), <i>qb_atomic_init</i>(3), <i>qb_atomic_pointer_get</i>(3), <i>qb_atomic_int_exchange_and_add</i>(3), <i>qb_atomic_pointer_set</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Sebastian Wilhelmi</p>
