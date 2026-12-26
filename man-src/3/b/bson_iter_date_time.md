---

title: "bson_iter_date_time(3)"
name: "bson_iter_date_time"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_date_time/"
description: "bson_iter_date_time – The bson_iter_date_time() function shall return the number of milliseconds since the UNIX epoch, as contained in the BSON_TYPE_DATE_TIME element."
---

<pre><code>#define BSON_ITER_HOLDS_DATE_TIME(iter) \
   (bson_iter_type ((iter)) == BSON_TYPE_DATE_TIME)
int64_t
bson_iter_date_time (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The bson_iter_date_time() function shall return the number of milliseconds since the UNIX epoch, as contained in the BSON_TYPE_DATE_TIME element.</p> <h2>RETURNS</h2>
<p>A 64-bit integer containing the number of milliseconds since the UNIX epoch.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
