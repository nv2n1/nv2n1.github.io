---
title: "ec_comp_item_get_current(3)"
name: "ec_comp_item_get_current"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_comp_item_get_current/"
description: "ec_comp_item_get_current – Get the current string value (before completion) of a completion item."
---

<p>ec_comp_item_get_current – Get the current string value (before completion) of a completion item.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/complete.h&gt;
const char * ec_comp_item_get_current(
    const struct ec_comp_item   *item   /* The completion item. */
);</code></pre><h2>RETURN VALUE</h2>
<p>The current string of this item.</p> <h2>SEE ALSO</h2>
<p><i>ec_comp_add_item</i>(3), <i>ec_comp_count</i>(3), <i>ec_comp_item_set_str</i>(3), <i>ec_complete</i>(3), <i>ec_comp_get_attrs</i>(3), <i>ec_comp_group_get_attrs</i>(3), <i>ec_comp_iter_next</i>(3), <i>ec_comp_item_get_node</i>(3), <i>ec_comp_iter_first</i>(3), <i>ec_comp_group_get_node</i>(3), <i>ec_complete_strvec_expand</i>(3), <i>ec_comp_free</i>(3), <i>ec_comp_get_cur_pstate</i>(3), <i>ec_complete_unknown</i>(3), <i>ec_complete_strvec</i>(3), <i>ec_comp_item_get_grp</i>(3), <i>ec_comp_item_get_type</i>(3), <i>ec_comp_item_get_str</i>(3), <i>ec_comp_item_set_display</i>(3), <i>ec_complete_child</i>(3), <i>ec_comp</i>(3), <i>ec_comp_item_get_display</i>(3), <i>ec_comp_item_get_completion</i>(3), <i>ec_comp_group_get_pstate</i>(3), <i>ec_comp_dump</i>(3), <i>ec_comp_merge</i>(3), <i>ec_comp_item_set_completion</i>(3), <i>ec_comp_get_cur_group</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
