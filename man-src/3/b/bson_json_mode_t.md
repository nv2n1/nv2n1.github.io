---
title: "bson_json_mode_t(3)"
name: "bson_json_mode_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_json_mode_t/"
description: "BSON JSON encoding mode enumeration"
---

<p>BSON JSON encoding mode enumeration</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson.h&gt;
typedef enum {
   BSON_JSON_MODE_LEGACY,
   BSON_JSON_MODE_CANONICAL,
   BSON_JSON_MODE_RELAXED,
} bson_json_mode_t;</code></pre><h2>DESCRIPTION</h2>
<p>The bson_json_mode_t enumeration contains all available modes for encoding BSON into MongoDB Extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json/extended-json.md&gt;.</p>
<p><b>See also:</b></p> <pre>bson_as_json_with_opts()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
