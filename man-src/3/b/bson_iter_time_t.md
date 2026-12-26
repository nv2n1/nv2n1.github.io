---

title: "bson_iter_time_t(3)"
name: "bson_iter_time_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_time_t/"
description: "bson_iter_time_t – The bson_iter_time_t() function shall return the number of seconds since the UNIX epoch, as contained in the BSON_TYPE_DATE_TIME element."
---

<pre><code>time_t
bson_iter_time_t (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The bson_iter_time_t() function shall return the number of seconds since the UNIX epoch, as contained in the BSON_TYPE_DATE_TIME element.</p> <h2>RETURNS</h2>
<p>A <b>time_t</b> containing the number of seconds since the UNIX epoch.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
