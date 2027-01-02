---
title: "mtbl_source(3)"
name: "mtbl_source"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtbl_source/"
description: "mtbl_source – obtain key-value entries from a data source"
---

<p>mtbl_source – obtain key-value entries from a data source</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mtbl.h&gt;
struct mtbl_iter *
mtbl_source_iter(const struct mtbl_source *s);
struct mtbl_iter *
mtbl_source_get(const struct mtbl_source *s, const uint8_t *key, size_t len_key);
struct mtbl_iter *
mtbl_source_get_prefix(
        const struct mtbl_source *s,
        const uint8_t *prefix, size_t len_prefix);
struct mtbl_iter *
mtbl_source_get_range(
        const struct mtbl_source *s,
        const uint8_t *key0, size_t len_key0,
        const uint8_t *key1, size_t len_key1);
mtbl_res
mtbl_source_write(const struct mtbl_source *s, struct mtbl_writer *w);
void
mtbl_source_destroy(struct mtbl_source **s);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mtbl_source</b> interface provides an abstraction for reading key-value entries from mtbl data sources.</p>
<p><b>mtbl_source_iter</b>() provides an iterator over all of the entries in the data source.</p>
<p><b>mtbl_source_get</b>() provides an exact match iterator which returns all entries whose key matches the key provided in the arguments <i>key</i> and <i>len_key</i>.</p>
<p><b>mtbl_source_get_prefix</b>() provides a prefix iterator which returns all entries whose keys start with <i>prefix</i> and are at least <i>len_prefix</i> bytes long.</p>
<p><b>mtbl_source_get_range</b>() provides a range iterator which returns all entries whose keys are between <i>key0</i> and <i>key1</i> inclusive.</p>
<p><b>mtbl_source_write</b>() is a convenience function for reading all of the entries from a source and writing them to an <b>mtbl_writer</b> object. It is equivalent to calling <b>mtbl_writer_add</b>() on all of the entries returned from <b>mtbl_source_iter</b>().</p> <h2>RETURN VALUE</h2>
<p><b>mtbl_source_iter</b>(), <b>mtbl_source_get</b>(), <b>mtbl_source_get_prefix</b>(), and <b>mtbl_source_get_range</b>() return <b>mtbl_iter</b> objects.</p>
<p><b>mtbl_source_write</b>() returns <b>mtbl_res_success</b> if all of the entries in the data source were successfully written to the <b>mtbl_writer</b> argument, and <b>mtbl_res_failure</b> otherwise.</p> <h2>SEE ALSO</h2>
<p><b>mtbl_iter</b>(3)</p>
