---
title: "ec_complete_strvec(3)"
name: "ec_complete_strvec"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_complete_strvec/"
description: "ec_complete_strvec – Get the list of completions from a string vector input."
---

<p>ec_complete_strvec – Get the list of completions from a string vector input.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/complete.h&gt;
struct ec_comp * ec_complete_strvec(
    const struct ec_node     *node,    /* The grammar graph. */
    const struct ec_strvec   *strvec   /* The input string vector. */
);</code></pre><h2>DESCRIPTION</h2>
<p>This function tries to complete the last element of the given string vector. For instance, to complete with file names in an equivalent of the <b>cat</b> shell command, the passed vector should be <b>[&quot;cat&quot;, &quot;&quot;]</b> (and not <b>[&quot;cat&quot;]</b>). To complete with files starting with <b>&quot;x&quot;</b>, the passed vector should be <b>[&quot;cat&quot;, &quot;x&quot;]</b>.</p>
<p>To get the completion list, the engine parses the beginning of the input using the grammar graph. The resulting parsing tree is saved and attached to each completion group.</p>
<p>The result is a <i>ec_comp</i> structure pointer, which contains several groups of completion items.</p> <h2>RETURN VALUE</h2>
<p>A pointer to the completion list on success, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_comp_add_item</i>(3), <i>ec_comp_count</i>(3), <i>ec_comp_item_set_str</i>(3), <i>ec_complete</i>(3), <i>ec_comp_get_attrs</i>(3), <i>ec_comp_group_get_attrs</i>(3), <i>ec_comp_iter_next</i>(3), <i>ec_comp_item_get_node</i>(3), <i>ec_comp_iter_first</i>(3), <i>ec_comp_item_get_current</i>(3), <i>ec_comp_group_get_node</i>(3), <i>ec_complete_strvec_expand</i>(3), <i>ec_comp_free</i>(3), <i>ec_comp_get_cur_pstate</i>(3), <i>ec_complete_unknown</i>(3), <i>ec_comp_item_get_grp</i>(3), <i>ec_comp_item_get_type</i>(3), <i>ec_comp_item_get_str</i>(3), <i>ec_comp_item_set_display</i>(3), <i>ec_complete_child</i>(3), <i>ec_comp</i>(3), <i>ec_comp_item_get_display</i>(3), <i>ec_comp_item_get_completion</i>(3), <i>ec_comp_group_get_pstate</i>(3), <i>ec_comp_dump</i>(3), <i>ec_comp_merge</i>(3), <i>ec_comp_item_set_completion</i>(3), <i>ec_comp_get_cur_group</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
