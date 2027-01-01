---
title: "ec_comp_count(3)"
name: "ec_comp_count"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_comp_count/"
description: "ec_comp_count – Get the number of completion items."
---

<p>ec_comp_count – Get the number of completion items.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/complete.h&gt;
size_t ec_comp_count(
    const struct ec_comp   *comp,  /* The completion list. */
    /*
     * A logical OR of flags among EC_COMP_UNKNOWN, EC_COMP_PARTIAL
     * and EC_COMP_FULL, to select the type to match.
     */
    enum ec_comp_type       type
);</code></pre><h2>DESCRIPTION</h2>
<p>Return the number of completion items that match a given type in a completion list.</p> <h2>STRUCTURES</h2>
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
<p>The number of matching items.</p> <h2>SEE ALSO</h2>
<p><i>ec_comp_add_item</i>(3), <i>ec_comp_item_set_str</i>(3), <i>ec_complete</i>(3), <i>ec_comp_get_attrs</i>(3), <i>ec_comp_group_get_attrs</i>(3), <i>ec_comp_iter_next</i>(3), <i>ec_comp_item_get_node</i>(3), <i>ec_comp_iter_first</i>(3), <i>ec_comp_item_get_current</i>(3), <i>ec_comp_group_get_node</i>(3), <i>ec_complete_strvec_expand</i>(3), <i>ec_comp_free</i>(3), <i>ec_comp_get_cur_pstate</i>(3), <i>ec_complete_unknown</i>(3), <i>ec_complete_strvec</i>(3), <i>ec_comp_item_get_grp</i>(3), <i>ec_comp_item_get_type</i>(3), <i>ec_comp_item_get_str</i>(3), <i>ec_comp_item_set_display</i>(3), <i>ec_complete_child</i>(3), <i>ec_comp</i>(3), <i>ec_comp_item_get_display</i>(3), <i>ec_comp_item_get_completion</i>(3), <i>ec_comp_group_get_pstate</i>(3), <i>ec_comp_dump</i>(3), <i>ec_comp_merge</i>(3), <i>ec_comp_item_set_completion</i>(3), <i>ec_comp_get_cur_group</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
