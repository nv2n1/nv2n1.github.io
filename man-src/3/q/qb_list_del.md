---
title: "qb_list_del(3)"
name: "qb_list_del"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_list_del/"
description: "qb_list_del – Delete an entry from the list."
---

<p>qb_list_del – Delete an entry from the list.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qblist.h&gt;
static void qb_list_del(
    struct qb_list_head   *_remove   /* the list item to remove */
);</code></pre><h2>PARAMS</h2>
<p><b>_remove </b><i>the list item to remove </i></p>  <h2>STRUCTURES</h2>
<pre><b></b>
<b>struct qb_list_head {</b>
<b></b>
<b></b>
<b>    </b><b>struct   </b><b></b><i>next</i><b>;</b>
<b></b><b></b>
<b>    </b><b>struct   </b><b></b><i>prev</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>SEE ALSO</h2>
<p><i>qb_list_empty</i>(3), <i>qb_list_add_tail</i>(3), <i>qb_list_add</i>(3), <i>qb_list_splice_tail</i>(3), <i>qb_list_length</i>(3), <i>qb_list_replace</i>(3), <i>qb_list_init</i>(3), <i>qb_list_splice</i>(3), <i>qb_list_is_last</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
