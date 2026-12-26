---

title: "bson_init_static(3)"
name: "bson_init_static"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_init_static/"
description: "bson_init_static – The bson_init_static() function shall initialize a read-only bson_t on the stack using the data provided."
---

<pre><code>bool
bson_init_static (bson_t *b, const uint8_t *data, size_t length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>b</b>: A bson_t.</li> <li><b>data</b>: A buffer to initialize with.</li> <li><b>length</b>: The length of <b>data</b> in bytes.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_init_static() function shall initialize a read-only bson_t on the stack using the data provided. No copies of the data will be made and therefore must remain valid for the lifetime of the bson_t.</p>
<p>The resulting <i>bson_t</i> has internal references and therefore must not be copied to avoid dangling pointers in the copy.</p>
<p>It is an error if <b>length</b> does not match the length embedded in the first four bytes of the BSON data in <b>data</b>.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if bson_t was successfully initialized, otherwise <b>false</b>. The function can fail if <b>data</b> or <b>length</b> are invalid.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
