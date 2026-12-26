---

title: "bson_oid_compare(3)"
name: "bson_oid_compare"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_oid_compare/"
description: "bson_oid_compare – The bson_oid_compare() function shall return a qsort() style value of a lexicographical sort of oid1 and oid2."
---

<pre><code>int
bson_oid_compare (const bson_oid_t *oid1, const bson_oid_t *oid2);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>oid1</b>: A bson_oid_t.</li> <li><b>oid2</b>: A bson_oid_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_oid_compare() function shall return a qsort() style value of a lexicographical sort of <b>oid1</b> and <b>oid2</b>.</p> <h2>RETURNS</h2>
<p>less than 0, 0, or greater than 0 based on the comparison.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
