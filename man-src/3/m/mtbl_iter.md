---
title: "mtbl_iter(3)"
name: "mtbl_iter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtbl_iter/"
description: "mtbl_iter – iterate over a sequence of key-value pairs"
---

<p>mtbl_iter – iterate over a sequence of key-value pairs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mtbl.h&gt;
mtbl_res
mtbl_iter_next(struct mtbl_iter *it,
        const uint8_t **key, size_t *len_key,
        const uint8_t **val, size_t *len_val);
void
mtbl_iter_destroy(struct mtbl_iter **it);
mtbl_res
mtbl_iter_seek(struct mtbl_iter *it,
        const uint8_t *key, size_t len_key);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mtbl_iter</b> interface is used to return a sequence of one or more key-value pairs. Once the caller obtains an <b>mtbl_iter</b> object, <b>mtbl_iter_next</b>() should be repeatedly called on it until there are no more key-value entries to retrieve, at which point the iterator object must be freed by calling <b>mtbl_iter_destroy</b>(). <b>mtbl_iter_seek</b>() can be called on the iterator to seek to a different location in the index without having to destroy the iterator and create a new one.</p> <h2>RETURN VALUE</h2>
<p><b>mtbl_iter_next</b>() returns <b>mtbl_res_success</b> if a key-value entry was successfully retrieved, in which case <i>key</i> and <i>val</i> will point to buffers of length <i>len_key</i> and <i>len_val</i> respectively. The value <b>mtbl_res_failure</b> is returned if there are no more entries to read, or if the <i>it</i> argument is NULL.</p> <h2>SEE ALSO</h2>
<p><b>mtbl_source</b>(3)</p>
