---
title: "Catmandu::Serializer::json_string(3)"
name: "catmandu-serializer-json_string"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-serializer-json_string/"
description: "Catmandu::Serializer – A (de)serializer from and to json strings"
---

<p>Catmandu::Serializer – A (de)serializer from and to json strings</p> <h2>DESCRIPTION</h2>
<pre>    serializer 'json' returns a binary utf-8 string,
    which only makes sense if you  send your data to column of type 'binary'
    use this serializer if your data column is a text field or a subtype of text
    (like json or jsonb in postgres)
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Serializer</p>
