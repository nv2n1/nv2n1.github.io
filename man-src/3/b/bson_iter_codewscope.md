---

title: "bson_iter_codewscope(3)"
name: "bson_iter_codewscope"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_codewscope/"
description: "bson_iter_codewscope – The bson_iter_codewscope() function acts similar to bson_iter_code() except for BSON_TYPE_CODEWSCOPE elements."
---

<pre><code>#define BSON_ITER_HOLDS_CODEWSCOPE(iter) \
   (bson_iter_type ((iter)) == BSON_TYPE_CODEWSCOPE)
const char *
bson_iter_codewscope (const bson_iter_t *iter,
                      uint32_t *length,
                      uint32_t *scope_len,
                      const uint8_t **scope);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>length</b>: An optional location for the length of the resulting UTF-8 encoded string.</li> <li><b>scope_len</b>: A optional location for the length of <b>scope</b>.</li> <li><b>scope</b>: An optional location to store the immutable raw scope BSON document.</li>
</ul><h2>DESCRIPTION</h2>
<p>The <b>bson_iter_codewscope()</b> function acts similar to bson_iter_code() except for BSON_TYPE_CODEWSCOPE elements. It also will provide a pointer to the buffer for scope, which can be loaded into a bson_t using bson_init_static().</p> <h2>RETURNS</h2>
<p>An UTF-8 encoded string containing the JavaScript code which should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
