---
title: "ec_dict(3)"
name: "ec_dict"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_dict/"
description: "ec_dict – Create a hash table."
---

<p>ec_dict – Create a hash table.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/dict.h&gt;
struct ec_dict * ec_dict(
    void  
);</code></pre><h2>RETURN VALUE</h2>
<p>The hash table, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_dict_iter</i>(3), <i>ec_dict_has_key</i>(3), <i>ec_dict_free</i>(3), <i>ec_dict_iter_get_val</i>(3), <i>ec_dict_len</i>(3), <i>ec_dict_dup</i>(3), <i>ec_dict_del</i>(3), <i>ec_dict_set</i>(3), <i>ec_dict_get</i>(3), <i>ec_dict_dump</i>(3), <i>ec_dict_iter_next</i>(3), <i>ec_dict_iter_get_key</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
