---
title: "qb_list_replace(3)"
name: "qb_list_replace"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_list_replace/"
description: "qb_list_replace – Replace old entry by new one."
---

<p>qb_list_replace – Replace old entry by new one.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qblist.h&gt;
static void qb_list_replace(
    struct qb_list_head   *old_one,  /* the element to be replaced */
    struct qb_list_head   *new_one   /* the new element to insert */
);</code></pre><h2>PARAMS</h2>
<p><b>old_one </b><i>the element to be replaced </i></p>
<p><b>new_one </b><i>the new element to insert </i></p>  <h2>STRUCTURES</h2>
<pre><b></b>
<b>struct qb_list_head {</b>
<b></b>
<b></b>
<b>    </b><b>struct   </b><b></b><i>next</i><b>;</b>
<b></b><b></b>
<b>    </b><b>struct   </b><b></b><i>prev</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>SEE ALSO</h2>
<p><i>qb_list_empty</i>(3), <i>qb_list_add_tail</i>(3), <i>qb_list_add</i>(3), <i>qb_list_splice_tail</i>(3), <i>qb_list_length</i>(3), <i>qb_list_init</i>(3), <i>qb_list_splice</i>(3), <i>qb_list_is_last</i>(3), <i>qb_list_del</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
