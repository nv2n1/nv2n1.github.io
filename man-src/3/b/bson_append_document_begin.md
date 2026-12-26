---

title: "bson_append_document_begin(3)"
name: "bson_append_document_begin"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_document_begin/"
description: "bson_append_document_begin – The bson_append_document_begin() function shall begin appending a sub-document to bson."
---

<pre><code>#define BSON_APPEND_DOCUMENT_BEGIN(b, key, child) \
   bson_append_document_begin (b, key, (int) strlen (key), child)
bool
bson_append_document_begin (bson_t *bson,
                            const char *key,
                            int key_length,
                            bson_t *child);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>child</b>: An uninitialized bson_t to be initialized as the sub-document.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_document_begin() function shall begin appending a sub-document to <b>bson</b>. Use <b>child</b> to add fields to the sub-document. When completed, call bson_append_document_end() to complete the element.</p>
<p><b>child</b> <i>MUST</i> be an uninitialized bson_t to avoid leaking memory.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if <b>bson</b> must grow larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
