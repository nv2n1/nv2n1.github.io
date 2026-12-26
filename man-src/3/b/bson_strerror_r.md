---

title: "bson_strerror_r(3)"
name: "bson_strerror_r"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_strerror_r/"
description: "bson_strerror_r – This is a portability wrapper around strerror()."
---

<pre><code>char *
bson_strerror_r (int err_code, char *buf, size_t buflen);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>err_code</b>: An errno.</li> <li><b>buf</b>: A location to store the string.</li> <li><b>buflen</b>: The size of <b>buf</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>This is a portability wrapper around <b>strerror()</b>.</p> <h2>RETURNS</h2>
<p>The passed in <b>buf</b> parameter or an internal string.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
