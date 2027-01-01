---
title: "ec_node_dynlist(3)"
name: "ec_node_dynlist"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_dynlist/"
description: "ec_node_dynlist – Create a dynlist node."
---

<p>ec_node_dynlist – Create a dynlist node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_dynlist.h&gt;
struct ec_node * ec_node_dynlist(
    const char                 *id,      /* The node identifier. */
    /*
     * The function that returns the list of object names as a string vector.
     */
    ec_node_dynlist_get_t       get,
    void                       *opaque,  /* A user pointer passed to the get function. */
    /*
     * The regular expression defining the valid pattern for object names.
     */
    const char                 *re_str,
    enum ec_node_dynlist_flags  flags    /* Customize parsing and completion behavior. */
);</code></pre><h2>DESCRIPTION</h2>
<p>The parsing and completion depend on a list returned by a user-provided callback, a regular expression, and flags.</p> <h2>STRUCTURES</h2>
<pre><b></b>
<b>enum ec_node_dynlist_flags {</b>
<b></b>
<b></b>
<b>    </b><b>  </b><b></b><i>DYNLIST_MATCH_LIST</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>DYNLIST_MATCH_REGEXP</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>DYNLIST_EXCLUDE_LIST</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>The dynlist grammar node, or NULL on error.</p>  <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
