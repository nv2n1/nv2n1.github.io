---
title: "mtbl_writer(3)"
name: "mtbl_writer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtbl_writer/"
description: "mtbl_writer – create an MTBL file"
---

<p>mtbl_writer – create an MTBL file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mtbl.h&gt;</code></pre><p>Writer objects:</p><pre><code>struct mtbl_writer *
mtbl_writer_init(const char *fname, const struct mtbl_writer_options *wopt);
struct mtbl_writer *
mtbl_writer_init_fd(int fd, const struct mtbl_writer_options *wopt);
void
mtbl_writer_destroy(struct mtbl_writer **w);
mtbl_res
mtbl_writer_add(struct mtbl_writer *w,
        const uint8_t *key, size_t len_key,
        const uint8_t *val, size_t len_val);</code></pre><p>Writer options:</p><pre><code>struct mtbl_writer_options *
mtbl_writer_options_init(void);
void
mtbl_writer_options_destroy(struct mtbl_writer_options **wopt);
void
mtbl_writer_options_set_compression(
        struct mtbl_writer_options *wopt,
        mtbl_compression_type compression_type);
void
mtbl_writer_options_set_compression_level(
        struct mtbl_writer_options *wopt,
        int compression_level);
void
mtbl_writer_options_set_block_size(
        struct mtbl_writer_options *wopt,
        size_t block_size);
void
mtbl_writer_options_set_block_restart_interval(
        struct mtbl_writer_options *wopt,
        size_t block_restart_interval);</code></pre><h2>DESCRIPTION</h2>
<p>MTBL files are written to disk by creating an <b>mtbl_writer</b> object, calling <b>mtbl_writer_add</b>() for each key-value entry, and then calling <b>mtbl_writer_destroy</b>().</p>
<p><b>mtbl_writer_add</b>() copies key-value pairs from the caller into the <b>mtbl_writer</b> object. Keys are specified as a pointer to a buffer, <i>key</i>, and the length of that buffer, <i>len_key</i>. Values are specified as a pointer to a buffer, <i>val</i>, and the length of that buffer, <i>len_val</i>.</p>
<p>Keys must be in sorted, lexicographical byte order. The same key may not be added to an <b>mtbl_writer</b> more than once. If the input entries are not sorted or may contain duplicate keys, then the <b>mtbl_sorter</b>(3) interface should be used instead.</p>
<p><b>mtbl_writer</b> objects may be created by calling <b>mtbl_writer_init</b>() with an <i>fname</i> argument specifying a filename to be created. The filename must not already exist on the filesystem. Or, <b>mtbl_writer_init_fd</b>() may be called with an <i>fd</i> argument specifying an open, writable file descriptor. Prior to the call, moving <i>fd</i>'s cursor via <b><a href="/docs/linux/man/2-write/">write</a></b>(2) or <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) will have the effect of reserving the file’s initial bytes for non-MTBL use. MTBL will only write at, or above the current offset. Thereafter, only <b>mtbl_writer</b> may access this <i>fd</i> (including closing it), and no other writes may be made to the underlying file above the first offset of the MTBL data. The MTBL data must be last in the file.</p>
<p>If the <i>wopt</i> parameter to <b>mtbl_writer_init</b>() or <b>mtbl_writer_init_fd</b>() is non-NULL, the parameters specified in the <b>mtbl_writer_options</b> object will be configured into the <b>mtbl_writer</b> object.</p> <h3>Writer options</h3>
<p><b>compression</b> <br/>
</p> <p>Specifies the compression algorithm to use on data blocks. Possible values are <b>MTBL_COMPRESSION_NONE</b>, <b>MTBL_COMPRESSION_SNAPPY</b>, <b>MTBL_COMPRESSION_LZ4</b>, <b>MTBL_COMPRESSION_LZ4HC</b>, <b>MTBL_COMPRESSION_ZSTD</b>, or <b>MTBL_COMPRESSION_ZLIB</b> (the default).</p> <p><b>compression_level</b> <br/>
</p> <p>Specifies the compression level to use on data blocks, if the selected compression algorithm supports different compression levels. The compression algorithms which support different compression levels are <b>MTBL_COMPRESSION_LZ4HC</b> (0-16), <b>MTBL_COMPRESSION_ZSTD</b> (1-22), and <b>MTBL_COMPRESSION_ZLIB</b> (0-9). Other compression algorithms ignore this option, and compression levels outside the ranges supported by the algorithm will be silently clamped to the minimum or maximum supported level. If not specified, a reasonable default will be used.</p> <p><b>block_size</b> <br/>
</p> <p>The maximum size of uncompressed data blocks, specified in bytes. The default is 8 kilobytes.</p> <p><b>block_restart_interval</b> <br/>
</p> <p>How frequently to restart intra-block key prefix compression. The default is every 16 keys.</p> <h2>RETURN VALUE</h2>
<p><b>mtbl_writer_init</b>() and <b>mtbl_writer_init_fd</b>() return NULL on failure, and non-NULL on success.</p>
<p><b>mtbl_writer_add</b>() returns <b>mtbl_res_success</b> if the key-value entry was successfully copied into the <b>mtbl_writer</b> object, and <b>mtbl_res_failure</b> if not, for instance if there has been a key-ordering violation.</p>
