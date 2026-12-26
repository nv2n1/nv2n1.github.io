---

title: "bson_iter_init_find_case(3)"
name: "bson_iter_init_find_case"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_init_find_case/"
description: "bson_iter_init_find_case – This function is identical to bson_iter_init() && bson_iter_find_case()."
---

<pre><code>bool
bson_iter_init_find_case (bson_iter_t *iter,
                          const bson_t *bson,
                          const char *key);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: A key to locate after initializing the iter.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function is identical to <b>bson_iter_init() &amp;&amp; bson_iter_find_case()</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
