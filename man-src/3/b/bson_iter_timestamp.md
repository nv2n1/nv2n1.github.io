---

title: "bson_iter_timestamp(3)"
name: "bson_iter_timestamp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_timestamp/"
description: "bson_iter_timestamp – The BSON_TYPE_TIMESTAMP type is not a date/time and is typically used for intra-server communication."
---

<pre><code>#define BSON_ITER_HOLDS_TIMESTAMP(iter) \
   (bson_iter_type ((iter)) == BSON_TYPE_TIMESTAMP)
void
bson_iter_timestamp (const bson_iter_t *iter,
                     uint32_t *timestamp,
                     uint32_t *increment);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>timestamp</b>: A uint32_t.</li> <li><b>increment</b>: A uint32_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The BSON_TYPE_TIMESTAMP type is not a date/time and is typically used for intra-server communication.</p>
<p>You probably want bson_iter_date_time().</p>
<p>The bson_iter_timestamp() function shall return the contents of a BSON_TYPE_TIMESTAMP element. It is invalid to call this function while observing an element that is not of type BSON_TYPE_TIMESTAMP.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
