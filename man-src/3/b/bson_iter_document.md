---

title: "bson_iter_document(3)"
name: "bson_iter_document"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_document/"
description: "bson_iter_document – The bson_iter_document() function shall retrieve the raw buffer of a sub-document from iter."
---

<pre><code>#define BSON_ITER_HOLDS_DOCUMENT(iter) \
   (bson_iter_type ((iter)) == BSON_TYPE_DOCUMENT)
void
bson_iter_document (const bson_iter_t *iter,
                    uint32_t *document_len,
                    const uint8_t **document);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>document_len</b>: A location for the length of the document in bytes.</li> <li><b>document</b>: A location for the document buffer.</li>
</ul><h2>DESCRIPTION</h2>
<p>The <b>bson_iter_document()</b> function shall retrieve the raw buffer of a sub-document from <b>iter</b>. <b>iter</b> <i>MUST</i> be on an element that is of type BSON_TYPE_DOCUMENT. This can be verified with bson_iter_type() or the <b>BSON_ITER_HOLDS_DOCUMENT()</b> macro.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
