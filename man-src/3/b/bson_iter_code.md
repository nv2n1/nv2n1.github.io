---

title: "bson_iter_code(3)"
name: "bson_iter_code"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_code/"
description: "bson_iter_code – This function returns the contents of a BSON_TYPE_CODE field."
---

<pre><code>#define BSON_ITER_HOLDS_CODE(iter) (bson_iter_type ((iter)) == BSON_TYPE_CODE)
const char *
bson_iter_code (const bson_iter_t *iter, uint32_t *length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>length</b>: A location for the length of the UTF-8 encoded string or NULL.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function returns the contents of a BSON_TYPE_CODE field. The length of the string is stored in <b>length</b> if non-NULL.</p>
<p>It is invalid to call this function on a field that is not of type BSON_TYPE_CODE.</p> <h2>RETURNS</h2>
<p>A UTF-8 encoded string which should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
