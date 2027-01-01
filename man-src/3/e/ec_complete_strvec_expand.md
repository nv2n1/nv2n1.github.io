---
title: "ec_complete_strvec_expand(3)"
name: "ec_complete_strvec_expand"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_complete_strvec_expand/"
description: "ec_complete_strvec_expand – Return a new string vector based on the provided one using completion to expand non-ambiguous tokens to their full value."
---

<p>ec_complete_strvec_expand – Return a new string vector based on the provided one using completion to expand non-ambiguous tokens to their full value.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/complete.h&gt;
struct ec_strvec * ec_complete_strvec_expand(
    const struct ec_node     *node,    /* The grammar graph. */
    enum ec_comp_type         type,    /* Completion item type to consider. */
    const struct ec_strvec   *strvec   /* The input string vector. */
);</code></pre><h2>STRUCTURES</h2>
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
<p>A new string vector with non-ambiguous tokens expanded, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_comp_add_item</i>(3), <i>ec_comp_count</i>(3), <i>ec_comp_item_set_str</i>(3), <i>ec_complete</i>(3), <i>ec_comp_get_attrs</i>(3), <i>ec_comp_group_get_attrs</i>(3), <i>ec_comp_iter_next</i>(3), <i>ec_comp_item_get_node</i>(3), <i>ec_comp_iter_first</i>(3), <i>ec_comp_item_get_current</i>(3), <i>ec_comp_group_get_node</i>(3), <i>ec_comp_free</i>(3), <i>ec_comp_get_cur_pstate</i>(3), <i>ec_complete_unknown</i>(3), <i>ec_complete_strvec</i>(3), <i>ec_comp_item_get_grp</i>(3), <i>ec_comp_item_get_type</i>(3), <i>ec_comp_item_get_str</i>(3), <i>ec_comp_item_set_display</i>(3), <i>ec_complete_child</i>(3), <i>ec_comp</i>(3), <i>ec_comp_item_get_display</i>(3), <i>ec_comp_item_get_completion</i>(3), <i>ec_comp_group_get_pstate</i>(3), <i>ec_comp_dump</i>(3), <i>ec_comp_merge</i>(3), <i>ec_comp_item_set_completion</i>(3), <i>ec_comp_get_cur_group</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
