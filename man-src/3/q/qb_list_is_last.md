---
title: "qb_list_is_last(3)"
name: "qb_list_is_last"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_list_is_last/"
description: "qb_list_is_last – Tests whether list is the last entry in list head."
---

<p>qb_list_is_last – Tests whether list is the last entry in list head.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qblist.h&gt;
static int qb_list_is_last(
    const struct qb_list_head   *list,  /* the entry to test */
    const struct qb_list_head   *head   /* the head of the list */
);</code></pre><h2>PARAMS</h2>
<p><b>list </b><i>the entry to test </i></p>
<p><b>head </b><i>the head of the list </i></p>  <h2>STRUCTURES</h2>
<pre><b></b>
<b>struct qb_list_head {</b>
<b></b>
<b></b>
<b>    </b><b>struct   </b><b></b><i>next</i><b>;</b>
<b></b><b></b>
<b>    </b><b>struct   </b><b></b><i>prev</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>boolean true/false</p> <h2>SEE ALSO</h2>
<p><i>qb_list_empty</i>(3), <i>qb_list_add_tail</i>(3), <i>qb_list_add</i>(3), <i>qb_list_splice_tail</i>(3), <i>qb_list_length</i>(3), <i>qb_list_replace</i>(3), <i>qb_list_init</i>(3), <i>qb_list_splice</i>(3), <i>qb_list_del</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
