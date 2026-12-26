---

title: "bson_reader_set_destroy_func(3)"
name: "bson_reader_set_destroy_func"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reader_set_destroy_func/"
description: "bson_reader_set_destroy_func – Allows for setting a callback to be executed when a reader is destroyed."
---

<pre><code>void
bson_reader_set_destroy_func (bson_reader_t *reader,
                              bson_reader_destroy_func_t func);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>reader</b>: A bson_reader_t.</li> <li><b>func</b>: A bson_reader_destroy_func_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Allows for setting a callback to be executed when a reader is destroyed. This should only be used by implementations implementing their own read callbacks.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
