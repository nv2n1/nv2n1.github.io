---
title: "ec_comp_item_set_display(3)"
name: "ec_comp_item_set_display"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_comp_item_set_display/"
description: "ec_comp_item_set_display – Set the display value of an item."
---

<p>ec_comp_item_set_display – Set the display value of an item.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/complete.h&gt;
int ec_comp_item_set_display(
    struct ec_comp_item   *item,     /* The completion item to update. */
    const char            *display   /* The new display string. */
);</code></pre><h2>DESCRIPTION</h2>
<p>The display string corresponds to what is displayed when listing the possible completions. Some nodes like ec_node_file() change the default value to display the base name instead of the full path.</p> <h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_comp_add_item</i>(3), <i>ec_comp_count</i>(3), <i>ec_comp_item_set_str</i>(3), <i>ec_complete</i>(3), <i>ec_comp_get_attrs</i>(3), <i>ec_comp_group_get_attrs</i>(3), <i>ec_comp_iter_next</i>(3), <i>ec_comp_item_get_node</i>(3), <i>ec_comp_iter_first</i>(3), <i>ec_comp_item_get_current</i>(3), <i>ec_comp_group_get_node</i>(3), <i>ec_complete_strvec_expand</i>(3), <i>ec_comp_free</i>(3), <i>ec_comp_get_cur_pstate</i>(3), <i>ec_complete_unknown</i>(3), <i>ec_complete_strvec</i>(3), <i>ec_comp_item_get_grp</i>(3), <i>ec_comp_item_get_type</i>(3), <i>ec_comp_item_get_str</i>(3), <i>ec_complete_child</i>(3), <i>ec_comp</i>(3), <i>ec_comp_item_get_display</i>(3), <i>ec_comp_item_get_completion</i>(3), <i>ec_comp_group_get_pstate</i>(3), <i>ec_comp_dump</i>(3), <i>ec_comp_merge</i>(3), <i>ec_comp_item_set_completion</i>(3), <i>ec_comp_get_cur_group</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
