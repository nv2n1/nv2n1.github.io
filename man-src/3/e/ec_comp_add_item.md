---
title: "ec_comp_add_item(3)"
name: "ec_comp_add_item"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_comp_add_item/"
description: "ec_comp_add_item – Add an item in completion list."
---

<p>ec_comp_add_item – Add an item in completion list.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/complete.h&gt;
struct ec_comp_item * ec_comp_add_item(
    struct ec_comp         *comp,     /* The current completion list. */
    const struct ec_node   *node,     /* The node issuing the completion item. */
    enum ec_comp_type       type,     /* The type of the item. */
    const char             *current,  /* The incomplete string being completed. */
    const char             *full      /* The string fully completed. */
);</code></pre><h2>DESCRIPTION</h2>
<p>This function can be called by a node during the completion process, for each completion item that should be added to the list. This is typically done in terminal nodes, like <i>ec_node_str()</i> or ec_node_file().</p>
<p>Create a new completion item, and add it into the completion list. A completion item has a type, which can be:</p> <h2>STRUCTURES</h2>
<pre><b></b>
<b>enum ec_comp_type {</b>
<b></b>
<b></b>
<b>    </b><b>  </b><b></b><i>EC_COMP_UNKNOWN</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>EC_COMP_FULL</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>EC_COMP_PARTIAL</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>EC_COMP_ALL</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>The item that was added in the list on success, or NULL on error. Note: do not free the returned value, as it is referenced by the completion list. It is returned in case it needs to be modified, for instance with <i>ec_comp_item_set_display()</i>.</p> <h2>SEE ALSO</h2>
<p><i>ec_comp_count</i>(3), <i>ec_comp_item_set_str</i>(3), <i>ec_complete</i>(3), <i>ec_comp_get_attrs</i>(3), <i>ec_comp_group_get_attrs</i>(3), <i>ec_comp_iter_next</i>(3), <i>ec_comp_item_get_node</i>(3), <i>ec_comp_iter_first</i>(3), <i>ec_comp_item_get_current</i>(3), <i>ec_comp_group_get_node</i>(3), <i>ec_complete_strvec_expand</i>(3), <i>ec_comp_free</i>(3), <i>ec_comp_get_cur_pstate</i>(3), <i>ec_complete_unknown</i>(3), <i>ec_complete_strvec</i>(3), <i>ec_comp_item_get_grp</i>(3), <i>ec_comp_item_get_type</i>(3), <i>ec_comp_item_get_str</i>(3), <i>ec_comp_item_set_display</i>(3), <i>ec_complete_child</i>(3), <i>ec_comp</i>(3), <i>ec_comp_item_get_display</i>(3), <i>ec_comp_item_get_completion</i>(3), <i>ec_comp_group_get_pstate</i>(3), <i>ec_comp_dump</i>(3), <i>ec_comp_merge</i>(3), <i>ec_comp_item_set_completion</i>(3), <i>ec_comp_get_cur_group</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
