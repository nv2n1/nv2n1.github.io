---
title: "ec_config_schema_dump(3)"
name: "ec_config_schema_dump"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_config_schema_dump/"
description: "ec_config_schema_dump – Dump a configuration schema array."
---

<p>ec_config_schema_dump – Dump a configuration schema array.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/config.h&gt;
void ec_config_schema_dump(
    FILE                            *out,     /* Output stream on which the dump will be sent. */
    /*
     * Pointer to the first element of the schema array. The array must be
     * terminated by a sentinel entry {.type == EC_CONFIG_TYPE_NONE}.
     */
    const struct ec_config_schema   *schema,
    const char                      *name     /* The name of the schema. */
);</code></pre><h2>STRUCTURES</h2>
<pre>Structure describing the format of a configuration value.
This structure is used in a const array which is referenced by a struct <i>ec_config</i>. Each entry of the array represents a key/value storage of the configuration dictionary.
<b></b>
<b>struct ec_config_schema {</b>
<b></b>
<b></b>
<b>    </b><b>enum   </b><b></b><i>flags</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>SEE ALSO</h2>
<p><i>ec_config_schema_sub</i>(3), <i>ec_config_u64</i>(3), <i>ec_config_list_del</i>(3), <i>ec_config_dict</i>(3), <i>ec_config_count</i>(3), <i>ec_config_i64</i>(3), <i>ec_config_list_next</i>(3), <i>ec_config_get_type</i>(3), <i>ec_config_dict_set</i>(3), <i>ec_config_list_first</i>(3), <i>ec_config_schema_type</i>(3), <i>ec_config_node</i>(3), <i>ec_config_list</i>(3), <i>ec_config_cmp</i>(3), <i>ec_node_config_node_list_to_table</i>(3), <i>ec_config_key_is_reserved</i>(3), <i>ec_config_string</i>(3), <i>ec_config_dict_get</i>(3), <i>ec_config_free</i>(3), <i>ec_node_config_node_list_from_vargs</i>(3), <i>ec_config_list_add</i>(3), <i>ec_config_schema_validate</i>(3), <i>ec_config_schema_lookup</i>(3), <i>ec_config_validate</i>(3), <i>ec_config_dup</i>(3), <i>ec_config_dump</i>(3), <i>ec_config_dict_del</i>(3), <i>ec_config_bool</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
