---
title: "ec_editline_interact(3)"
name: "ec_editline_interact"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_editline_interact/"
description: "ec_editline_interact – Interact with the user until exit."
---

<p>ec_editline_interact – Interact with the user until exit.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/editline.h&gt;
int ec_editline_interact(
    struct ec_editline          *editline,       /* The pointer to the ec_editline structure. */
    /*
     * Optional function pointer executed before each loop iteration to check
     * if loop should be exited (when the function return true).
     */
    ec_editline_check_exit_cb_t  check_exit_cb,
    void                        *opaque          /* User pointer, passed as-is to check_exit_cb(). */
);</code></pre><h2>DESCRIPTION</h2>
<p>Run the command line, parsing and completing commands on demand. When a command is parsed successfully, invoke the callback attached to the grammar node as a <i>EC_INTERACT_CB_ATTR</i> attribute. The callback type must be <i>ec_interact_command_cb_t</i>.</p>
<p>On EOF, or if check_exit() function returns true, exit from the interactive loop.</p> <h2>RETURN VALUE</h2>
<p>0 if interactive loop exited gracefully, or -1 on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_editline_get_el</i>(3), <i>ec_editline_set_prompt</i>(3), <i>ec_editline_complete</i>(3), <i>ec_editline_set_prompt_esc</i>(3), <i>ec_editline_parse</i>(3), <i>ec_editline_free</i>(3), <i>ec_editline_term_size</i>(3), <i>ec_editline_gets</i>(3), <i>ec_editline_set_node</i>(3), <i>ec_editline_set_history</i>(3), <i>ec_editline</i>(3), <i>ec_editline_get_node</i>(3), <i>ec_editline_curline</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
