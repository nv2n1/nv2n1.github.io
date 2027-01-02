---
title: "mtbl_sorter(3)"
name: "mtbl_sorter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtbl_sorter/"
description: "mtbl_sorter – sort a sequence of unordered key-value pairs"
---

<p>mtbl_sorter – sort a sequence of unordered key-value pairs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mtbl.h&gt;</code></pre><p>Sorter objects:</p><pre><code>struct mtbl_sorter *
mtbl_sorter_init(const struct mtbl_sorter_options *sopt);
void
mtbl_sorter_destroy(struct mtbl_sorter **s);
mtbl_res
mtbl_sorter_add(struct mtbl_sorter *s,
        const uint8_t *key, size_t len_key,
        const uint8_t *val, size_t len_val);
mtbl_res
mtbl_sorter_write(struct mtbl_sorter *s, struct mtbl_writer *w);
struct mtbl_iter *
mtbl_sorter_iter(struct mtbl_sorter *s);</code></pre><p>Sorter options:</p><pre><code>struct mtbl_sorter_options *
mtbl_sorter_options_init(void);
void
mtbl_sorter_options_destroy(struct mtbl_sorter_options **sopt);
void
mtbl_sorter_options_set_merge_func(
        struct mtbl_sorter_options *sopt,
        mtbl_merge_func fp,
        void *clos);
void
mtbl_sorter_options_set_temp_dir(
        struct mtbl_sorter_options *sopt,
        const char *temp_dir);
void
mtbl_sorter_options_set_max_memory(
        struct mtbl_sorter_options *sopt,
        size_t max_memory);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mtbl_sorter</b> interface accepts a sequence of key-value pairs with keys in arbitrary order and provides these entries in sorted order. The sorted entries may be consumed via the <b>mtbl_iter</b> interface using the <b>mtbl_sorter_iter</b>() function, or they may be dumped to an <b>mtbl_writer</b> object using the <b>mtbl_sorter_write</b>() function. The <b>mtbl_sorter</b> implementation buffers entries in memory up to a configurable limit before sorting them and writing them to disk in chunks. When the caller has finishing adding entries and requests the sorted output, entries from these sorted chunks are then read back and merged. (Thus, <b>mtbl_sorter</b>(3) is an &quot;external sorting&quot; implementation.)</p>
<p>Because the MTBL format does not allow duplicate keys, the caller must provide a function which will accept a key and two conflicting values for that key and return a replacement value. This function may be called multiple times for the same key if the same key is inserted more than twice. See <b>mtbl_merger</b>(3) for further details about the merge function.</p>
<p><b>mtbl_sorter</b> objects are created with the <b>mtbl_sorter_init</b>() function, which requires a non-NULL <i>sopt</i> argument which has been configured with a merge function <i>fp</i>.</p>
<p><b>mtbl_sorter_add</b>() copies key-value pairs from the caller into the <b>mtbl_sorter</b> object. Keys are specified as a pointer to a buffer, <i>key</i>, and the length of that buffer, <i>len_key</i>. Values are specified as a pointer to a buffer, <i>val</i>, and the length of that buffer, <i>len_val</i>.</p>
<p>Once the caller has finished adding entries to the <b>mtbl_sorter</b> object, either <b>mtbl_sorter_write</b>() or <b>mtbl_sorter_iter</b>() should be called in order to consume the sorted output. It is a runtime error to call <b>mtbl_sorter_add</b>() on an <b>mtbl_sorter</b> object after iteration has begun, and once the sorted output has been consumed, it is also a runtime error to call any other function but <b>mtbl_sorter_destroy</b>() on the depleted <b>mtbl_sorter</b> object.</p> <h3>Sorter options</h3>
<p><b>temp_dir</b> <br/>
</p> <p>Specifies the temporary directory to use. Defaults to /var/tmp.</p> <p><b>max_memory</b> <br/>
</p> <p>Specifies the maximum amount of memory to use for in-memory sorting, in bytes. Defaults to 1 Gigabyte. This specifies a limit on the total number of bytes allocated for key-value entries and does not include any allocation overhead.</p> <p><b>merge_func</b> <br/>
</p> <p>See <b>mtbl_merger</b>(3). An <b>mtbl_merger</b> object is used internally for the external sort.</p> <h2>RETURN VALUE</h2>
<p>If the merge function callback is unable to provide a merged value (that is, it fails to return a non-NULL value in its <i>merged_val</i> argument), the sort process will be aborted, and <b>mtbl_sorter_write</b>() or <b>mtbl_iter_next</b>() will return <b>mtbl_res_failure</b>.</p>
<p><b>mtbl_sorter_write</b>() returns <b>mtbl_res_success</b> if the sorted output was successfully written, and <b>mtbl_res_failure</b> otherwise.</p>
