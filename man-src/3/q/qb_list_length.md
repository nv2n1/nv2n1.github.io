---
title: "qb_list_length(3)"
name: "qb_list_length"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_list_length/"
description: "qb_list_length – Count the number of items in the list."
---

<p>qb_list_length – Count the number of items in the list.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qblist.h&gt;
static int32_t qb_list_length(
    struct qb_list_head   *head   /* the head for your list. */
);</code></pre><h2>PARAMS</h2>
<p><b>head </b><i>the head for your list. </i></p>  <h2>STRUCTURES</h2>
<pre><b></b>
<b>struct qb_list_head {</b>
<b></b>
<b></b>
<b>    </b><b>struct   </b><b></b><i>next</i><b>;</b>
<b></b><b></b>
<b>    </b><b>struct   </b><b></b><i>prev</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>length of the list.</p> <h2>SEE ALSO</h2>
<p><i>qb_list_empty</i>(3), <i>qb_list_add_tail</i>(3), <i>qb_list_add</i>(3), <i>qb_list_splice_tail</i>(3), <i>qb_list_replace</i>(3), <i>qb_list_init</i>(3), <i>qb_list_splice</i>(3), <i>qb_list_is_last</i>(3), <i>qb_list_del</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
