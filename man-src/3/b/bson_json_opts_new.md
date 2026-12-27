---
title: "bson_json_opts_new(3)"
name: "bson_json_opts_new"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_json_opts_new/"
description: "bson_json_opts_new – The bson_json_opts_new() function shall create a new bson_json_opts_t using the mode and length supplied."
---

<pre><code>bson_json_opts_t *
bson_json_opts_new (bson_json_mode_t mode, int32_t max_len);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>mode</b>: A bson_json_mode_t.</li> <li><b>max_len</b>: An int32_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_json_opts_new() function shall create a new bson_json_opts_t using the mode and length supplied. The <b>mode</b> member is a bson_json_mode_t defining the encoding mode.</p>
<p>The <b>max_len</b> member holds a maximum length for the resulting JSON string. Encoding will stop once the serialised string has reached this length. To encode the full BSON document, <b>BSON_MAX_LEN_UNLIMITED</b> can be used.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_json_opts_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
