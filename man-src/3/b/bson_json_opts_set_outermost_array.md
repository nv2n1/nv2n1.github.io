---
title: "bson_json_opts_set_outermost_array(3)"
name: "bson_json_opts_set_outermost_array"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_json_opts_set_outermost_array/"
description: "bson_json_opts_set_outermost_array – The bson_json_opts_set_outermost_array() function shall set the is_outermost_array variable on the bson_json_opts_t parameter using the boolean provided."
---

<pre><code>void
bson_json_opts_set_outermost_array (bson_json_opts_t *opts, bool is_outermost_array);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A bson_json_opts_t.</li> <li><b>is_outermost_array</b>: A value determining what we want to set the is_outermost_array variable to.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_json_opts_set_outermost_array() function shall set the <b>is_outermost_array</b> variable on the bson_json_opts_t parameter using the boolean provided.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
