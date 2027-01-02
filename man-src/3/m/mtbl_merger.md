---
title: "mtbl_merger(3)"
name: "mtbl_merger"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtbl_merger/"
description: "mtbl_merger – merge multiple MTBL data sources into a single output"
---

<p>mtbl_merger – merge multiple MTBL data sources into a single output</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mtbl.h&gt;</code></pre><p>Merger objects:</p><pre><code>struct mtbl_merger *
mtbl_merger_init(const struct mtbl_merger_options *mopt);
void
mtbl_merger_destroy(struct mtbl_merger **m);
void
mtbl_merger_add_source(struct mtbl_merger *m, const struct mtbl_source *s);
const struct mtbl_source *
mtbl_merger_source(struct mtbl_merger *m);</code></pre><p>Merger options:</p><pre><code>struct mtbl_merger_options *
mtbl_merger_options_init(void);
void
mtbl_merger_options_destroy(struct mtbl_merger_options **mopt);
void
mtbl_merger_options_set_merge_func(
        struct mtbl_merger_options *mopt,
        mtbl_merge_func fp,
        void *clos);
void
mtbl_merger_options_set_dupsort_func(
        struct mtbl_merger_options *mopt,
        mtbl_dupsort_func fp,
        void *clos);
typedef void
(*mtbl_merge_func)(void *clos,
        const uint8_t *key, size_t len_key,
        const uint8_t *val0, size_t len_val0,
        const uint8_t *val1, size_t len_val1,
        uint8_t **merged_val, size_t *len_merged_val);
typedef int
(*mtbl_dupsort_func)(void *clos,
        const uint8_t *key, size_t len_key,
        const uint8_t *val0, size_t len_val0,
        const uint8_t *val1, size_t 'len_val1);</code></pre><h2>DESCRIPTION</h2>
<p>Multiple MTBL data sources may be merged together using the <b>mtbl_merger</b> interface, which reads key-value entries from one or more sources and provides these entries in sorted order. The sorted entries may be consumed via the <b>mtbl_source</b>(3) and <b>mtbl_iter</b>(3) interfaces.</p>
<p>Because the MTBL format does not allow duplicate keys, the caller must provide a function which will accept a key and two conflicting values for that key and return a replacement value. This function may be called multiple times for the same key if more than two sources are being merged.</p>
<p><b>mtbl_merger</b> objects are created with the <b>mtbl_merger_init</b>() function, which requires a non-NULL <i>mopt</i> argument which has been configured with a merge function <i>fp</i>.</p>
<p>One or more <b>mtbl_reader</b> objects must be provided as input to the <b>mtbl_merger</b> object by calling <b>mtbl_merger_add_source</b>(). After the desired sources have been configured, <b>mtbl_merger_source</b>() should be called in order to consume the merged output via the <b>mtbl_source</b>(3) interface.</p> <h3>Merger options</h3>
<p><b>merge_func</b> <br/>
</p> <p>This option specifies a merge function callback, consisting of a function pointer <i>fp</i> and a pointer to user data <i>clos</i> which will be passed as the first argument to <i>fp</i>. The merge function callback will be used during iteration over the <b>mtbl_merger</b> object to merge entries with duplicate keys in the input sources.</p>
<p>The remaining arguments to the merge function are:</p>
<p><i>key</i> — pointer to the key for which there exist duplicate values.</p>
<p><i>len_key</i> — length of the key.</p>
<p><i>val0</i> — pointer to the first value.</p>
<p><i>len_val_0</i> — length of the first value.</p>
<p><i>val1</i> — pointer to the second value.</p>
<p><i>len_val_1</i> — length of the second value.</p>
<p><i>merged_val</i> — pointer to where the callee should place its merged value.</p>
<p><i>len_merged_val</i> — pointer to where the callee should place the length of its merged value.</p>
<p><i>merged_val</i> must be allocated with the system allocator, and the <b>mtbl_merger</b> interface takes responsibility for free()ing the value once it is no longer needed.</p>
<p>The callee may provide an empty value as the merged value, in which case <i>merged_val</i> must still contain an allocated, non-NULL value and <i>len_merged_val</i> must contain the value 0.</p>
<p>The callee may indicate an error by returning NULL in the <i>merged_val</i> argument, which will abort iteration over the <b>mtbl_merger</b> object.</p> <p><b>dupsort_func</b> <br/>
</p> <p>This option provides a comparison function for multiple data with the same key. It will be used to sort the data during the merge process. If the <b>merge_func</b> option is set to or left NULL, the <b>dupsort_func</b> will order the results returned by the merge process for data with identical keys.</p> <h2>RETURN VALUE</h2>
<p>If the merge function callback is unable to provide a merged value (that is, it fails to return a non-NULL value in its <i>merged_val</i> argument), the merge process will be aborted, and any iterators over the <b>mtbl_merger</b> object (via the <b>mtbl_source</b>(3) interface) will return <b>mtbl_res_failure</b>.</p>
