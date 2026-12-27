---
title: "bson_append_binary_uninit(3)"
name: "bson_append_binary_uninit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_binary_uninit/"
description: "bson_append_binary_uninit – The bson_append_binary_uninit() function is an alternative to bson_append_binary() which allows applications to assemble the contents of the binary field within the bson_t..."
---

<pre><code>#define BSON_APPEND_BINARY_UNINIT(b, key, subtype, val, len) \
   bson_append_binary_uninit (b, key, (int) strlen (key), subtype, val, len)
bool
bson_append_binary_uninit (bson_t *bson,
                           const char *key,
                           int key_length,
                           bson_subtype_t subtype,
                           uint8_t **binary,
                           uint32_t length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: The key name.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes or -1 to use strlen().</li> <li><b>subtype</b>: A bson_subtype_t indicating the binary subtype.</li> <li><b>binary</b>: Location for a pointer that will receive a writable pointer to the uninitialized binary data block.</li> <li><b>length</b>: The length of <b>buffer</b> in bytes.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_binary_uninit() function is an alternative to bson_append_binary() which allows applications to assemble the contents of the binary field within the bson_t, without an additional temporary buffer. On success, the caller MUST write to every byte of the binary data block if the resulting bson_t is to be used. The buffer that <b>binary</b> points to is only valid until the iterator's bson_t is otherwise modified or freed.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the uninitialized <b>binary</b> item was appended. The function will fail if appending <b>binary</b> grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
