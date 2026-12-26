---

title: "bson_strnlen(3)"
name: "bson_strnlen"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_strnlen/"
description: "bson_strnlen – A portable version of strnlen()."
---

<pre><code>size_t
bson_strnlen (const char *s, size_t maxlen);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>s</b>: A string.</li> <li><b>maxlen</b>: The maximum size of string to check.</li>
</ul><h2>DESCRIPTION</h2>
<p>A portable version of <b>strnlen()</b>.</p> <h2>RETURNS</h2>
<p>The length of <b>s</b> in bytes or <b>maxlen</b> if no <b>\0</b> was found.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
