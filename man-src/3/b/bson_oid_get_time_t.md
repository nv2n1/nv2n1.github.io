---

title: "bson_oid_get_time_t(3)"
name: "bson_oid_get_time_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_oid_get_time_t/"
description: "bson_oid_get_time_t – Fetches the generation time in seconds since the UNIX Epoch of oid."
---

<pre><code>time_t
bson_oid_get_time_t (const bson_oid_t *oid);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>oid</b>: A bson_oid_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the generation time in seconds since the UNIX Epoch of <b>oid</b>.</p> <h2>RETURNS</h2>
<p>A time_t containing the seconds since the UNIX epoch of <b>oid</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
