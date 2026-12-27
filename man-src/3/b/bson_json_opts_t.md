---
title: "bson_json_opts_t(3)"
name: "bson_json_opts_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_json_opts_t/"
description: "BSON to JSON encoding options"
---

<p>BSON to JSON encoding options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson.h&gt;
typedef struct _bson_json_opts_t bson_json_opts_t;
bson_json_opts_t *
bson_json_opts_new (bson_json_mode_t mode, int32_t max_len);
void
bson_json_opts_destroy (bson_json_opts_t *opts);</code></pre><h2>DESCRIPTION</h2>
<p>The bson_json_opts_t structure contains options for encoding BSON into MongoDB Extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json/extended-json.md&gt;.</p>
<p>The <b>mode</b> member is a bson_json_mode_t defining the encoding mode.</p>
<p>The <b>max_len</b> member holds a maximum length for the resulting JSON string. Encoding will stop once the serialised string has reached this length. To encode the full BSON document, <b>BSON_MAX_LEN_UNLIMITED</b> can be used.</p>
<p><b>See also:</b></p> <pre>bson_as_json_with_opts()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
