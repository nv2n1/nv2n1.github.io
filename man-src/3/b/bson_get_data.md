---

title: "bson_get_data(3)"
name: "bson_get_data"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_get_data/"
description: "bson_get_data – The bson_get_data() function shall return the raw buffer of a bson document."
---

<pre><code>const uint8_t *
bson_get_data (const bson_t *bson);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>bson</b>: A bson_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The bson_get_data() function shall return the raw buffer of a bson document. This can be used in conjunction with the <b>len</b> property of a bson_t if you want to copy the raw buffer around.</p> <h2>RETURNS</h2>
<p>A buffer which should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
