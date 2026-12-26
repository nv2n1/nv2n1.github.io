---

title: "bson_iter_timeval(3)"
name: "bson_iter_timeval"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_timeval/"
description: "bson_iter_timeval – The bson_iter_timeval() function shall return the number of seconds and microseconds since the UNIX epoch, as contained in the BSON_TYPE_DATE_TIME element into tv."
---

<pre><code>void
bson_iter_timeval (const bson_iter_t *iter, struct timeval *tv);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>tv</b>: A struct timeval.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_iter_timeval() function shall return the number of seconds and microseconds since the UNIX epoch, as contained in the BSON_TYPE_DATE_TIME element into <b>tv</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
