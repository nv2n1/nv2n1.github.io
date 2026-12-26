---

title: "bson_append_document_end(3)"
name: "bson_append_document_end"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_document_end/"
description: "bson_append_document_end – The bson_append_document_end() function shall complete the appending of a document with bson_append_document_begin()."
---

<pre><code>bool
bson_append_document_end (bson_t *bson, bson_t *child);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>child</b>: The child bson_t initialized in a call to bson_append_document_begin().</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_document_end() function shall complete the appending of a document with bson_append_document_begin(). <b>child</b> is invalid after calling this function.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
