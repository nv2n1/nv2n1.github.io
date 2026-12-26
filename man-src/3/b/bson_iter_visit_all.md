---

title: "bson_iter_visit_all(3)"
name: "bson_iter_visit_all"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_visit_all/"
description: "bson_iter_visit_all – A convenience function to iterate all remaining fields of iter using the callback vtable provided by visitor."
---

<pre><code>bool
bson_iter_visit_all (bson_iter_t *iter,
                     const bson_visitor_t *visitor,
                     void *data);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>visitor</b>: A bson_visitor_t.</li> <li><b>data</b>: Optional data for <b>visitor</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>A convenience function to iterate all remaining fields of <b>iter</b> using the callback vtable provided by <b>visitor</b>.</p> <h2>RETURNS</h2>
<p>Returns true if visitation was prematurely stopped by a callback function. Returns false either because all elements were visited <i>or</i> due to corrupt BSON.</p>
<p>See bson_visitor_t for examples of how to set your own callbacks to provide information about the location of corrupt or unsupported BSON document entries.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
