---
title: "mtbl_reader(3)"
name: "mtbl_reader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtbl_reader/"
description: "mtbl_reader – read an MTBL file"
---

<p>mtbl_reader – read an MTBL file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mtbl.h&gt;</code></pre><p>Reader objects:</p><pre><code>struct mtbl_reader *
mtbl_reader_init(const char *fname, const struct mtbl_reader_options *ropt);
struct mtbl_reader *
mtbl_reader_init_fd(int fd, const struct mtbl_reader_options *ropt);
void
mtbl_reader_destroy(struct mtbl_reader **r);
const struct mtbl_source *
mtbl_reader_source(struct mtbl_reader *r);
const struct mtbl_metadata *
mtbl_reader_metadata(struct mtbl_reader *r);</code></pre><p>Reader options:</p><pre><code>struct mtbl_reader_options *
mtbl_reader_options_init(void);
void
mtbl_reader_options_destroy(struct mtbl_reader_options **ropt);
void
mtbl_reader_options_set_verify_checksums(
        struct mtbl_reader_options *ropt,
        bool verify_checksums);
void
mtbl_reader_options_set_madvise_random(
        struct mtbl_reader_options *ropt,
        bool madvise_random);</code></pre><h2>DESCRIPTION</h2>
<p>MTBL files are accessed by creating an <b>mtbl_reader</b> object, calling <b>mtbl_reader_source</b>() to obtain an <b>mtbl_source</b> handle, and using the <b>mtbl_source</b>(3) interface to read entries.</p>
<p><b>mtbl_reader</b> objects may be created by calling <b>mtbl_reader_init</b>() with an <i>fname</i> argument specifying the filename to be opened, or <b>mtbl_reader_init_fd</b>() may be called with an <i>fd</i> argument specifying an open, readable file descriptor. Since MTBL files are immutable, the same MTBL file may be opened and read from concurrently by independent threads or processes.</p>
<p>If the <i>ropt</i> parameter to <b>mtbl_reader_init</b>() or <b>mtbl_reader_init_fd</b>() is non-NULL, the parameters specified in the <b>mtbl_reader_options</b> object will be configured into the <b>mtbl_reader</b> object.</p>
<p>File-level metadata may be accessed using the <b>mtbl_metadata</b>(3) interface, using the object returned by <b>mtbl_reader_metadata</b>(). Note that the metadata object is valid only as long as the reader object exists.</p> <h3>Reader options</h3>
<p><b>verify_checksums</b> <br/>
</p> <p>Specifies whether or not the CRC32C checksum on the index block and each data block should be verified or not. If <i>verify_checksums</i> is enabled, a checksum mismatch will cause a fatal runtime error. The default is to not verify index or data block checksums.</p> <p><b>madvise_random</b> <br/>
</p> <p>Specifies whether the kernel should be advised if the data access patterns are expected to be random or not. This may hurt some workloads but help others. The default is to not set this advisory information.</p>
<p>This option can be explicitly overridden by setting the environment variable <b>MTBL_READER_MADVISE_RANDOM</b> to the string <b>&quot;0&quot;</b> (force disable) or <b>&quot;1&quot;</b> (force enable).</p>
<p>This option only has any effect on systems that have the <b>posix_madvise</b> or <b>madvise</b> system calls.</p> <h2>RETURN VALUE</h2>
<p><b>mtbl_reader_init</b>() and <b>mtbl_reader_init_fd</b>() return NULL on failure, and non-NULL on success.</p>
