---
title: "ec_node_re_set_regexp(3)"
name: "ec_node_re_set_regexp"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_re_set_regexp/"
description: "ec_node_re_set_regexp – Set the regular expression on a regex node."
---

<p>ec_node_re_set_regexp – Set the regular expression on a regex node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_re.h&gt;
int ec_node_re_set_regexp(
    struct ec_node   *node,  /* The regex node. */
    /*
     * The regular expression pattern. It is duplicated internally.
     */
    const char       *re
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_node_re</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
