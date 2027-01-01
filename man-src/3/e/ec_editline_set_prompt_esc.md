---
title: "ec_editline_set_prompt_esc(3)"
name: "ec_editline_set_prompt_esc"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_editline_set_prompt_esc/"
description: "ec_editline_set_prompt_esc – Set editline escaped prompt."
---

<p>ec_editline_set_prompt_esc – Set editline escaped prompt.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/editline.h&gt;
int ec_editline_set_prompt_esc(
    struct ec_editline   *editline,  /* The pointer to the ec_editline structure. */
    const char           *prompt,    /* The prompt string to use. */
    char                  delim      /* The start/stop literal prompt character. */
);</code></pre><h2>DESCRIPTION</h2>
<p>From <a href="/docs/linux/man/3-el_set/">el_set</a>(3):</p>
<p>If the start/stop delim character is found in the prompt, the character itself is not printed, but characters after it are printed directly to the terminal without affecting the state of the current line. A subsequent second start/stop literal character ends this behavior. This is typically used to embed literal escape sequences that change the color/style of the terminal in the prompt. Note that the literal escape character cannot be the last character in the prompt, as the escape sequence is attached to the next character in the prompt.</p> <h2>RETURN VALUE</h2>
<p>0 on success, or -1 on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_editline_get_el</i>(3), <i>ec_editline_set_prompt</i>(3), <i>ec_editline_complete</i>(3), <i>ec_editline_parse</i>(3), <i>ec_editline_free</i>(3), <i>ec_editline_term_size</i>(3), <i>ec_editline_gets</i>(3), <i>ec_editline_interact</i>(3), <i>ec_editline_set_node</i>(3), <i>ec_editline_set_history</i>(3), <i>ec_editline</i>(3), <i>ec_editline_get_node</i>(3), <i>ec_editline_curline</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
