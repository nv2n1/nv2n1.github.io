---
title: "ec_config_key_is_reserved(3)"
name: "ec_config_key_is_reserved"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_config_key_is_reserved/"
description: "ec_config_key_is_reserved – Check if a key name is reserved in a config dict."
---

<p>ec_config_key_is_reserved – Check if a key name is reserved in a config dict.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/config.h&gt;
bool ec_config_key_is_reserved(
    const char   *name   /* The name of the key to test. */
);</code></pre><h2>DESCRIPTION</h2>
<p>Some key names are reserved and should not be used in configs.</p> <h2>RETURN VALUE</h2>
<p>True if the key name is reserved and must not be used, else false.</p> <h2>SEE ALSO</h2>
<p><i>ec_config_schema_sub</i>(3), <i>ec_config_u64</i>(3), <i>ec_config_list_del</i>(3), <i>ec_config_dict</i>(3), <i>ec_config_count</i>(3), <i>ec_config_schema_dump</i>(3), <i>ec_config_i64</i>(3), <i>ec_config_list_next</i>(3), <i>ec_config_get_type</i>(3), <i>ec_config_dict_set</i>(3), <i>ec_config_list_first</i>(3), <i>ec_config_schema_type</i>(3), <i>ec_config_node</i>(3), <i>ec_config_list</i>(3), <i>ec_config_cmp</i>(3), <i>ec_node_config_node_list_to_table</i>(3), <i>ec_config_string</i>(3), <i>ec_config_dict_get</i>(3), <i>ec_config_free</i>(3), <i>ec_node_config_node_list_from_vargs</i>(3), <i>ec_config_list_add</i>(3), <i>ec_config_schema_validate</i>(3), <i>ec_config_schema_lookup</i>(3), <i>ec_config_validate</i>(3), <i>ec_config_dup</i>(3), <i>ec_config_dump</i>(3), <i>ec_config_dict_del</i>(3), <i>ec_config_bool</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
