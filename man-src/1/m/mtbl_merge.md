---
title: "mtbl_merge(1)"
name: "mtbl_merge"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtbl_merge/"
description: "mtbl_merge – merge MTBL data from multiple input files into a single output file"
---

<p>mtbl_merge – merge MTBL data from multiple input files into a single output file</p> <h2>SYNOPSIS</h2>
<p>User-provided functions:</p><pre><code>typedef void *
(*mtbl_merge_init_func)(void);
typedef void
(*mtbl_merge_free_func)(void *clos);
typedef void
(*mtbl_merge_func)(void *clos,
        const uint8_t *key, size_t len_key,
        const uint8_t *val0, size_t len_val0,
        const uint8_t *val1, size_t len_val1,
        uint8_t **merged_val, size_t *len_merged_val);</code></pre><p>Command line tool:</p><pre><code>export MTBL_MERGE_DSO="libexample.so.0"
export MTBL_MERGE_FUNC_PREFIX="example_merge"
mtbl_merge [-b SIZE] [-c COMPRESSION] [-l LEVEL] INPUT [INPUT]... OUTPUT</code></pre><h2>DESCRIPTION</h2>
<p><b>mtbl_merge</b>(1) is a command-line driver for the <b>mtbl_merger</b>(3) interface. The <b>mtbl_merger</b>(3) interface requires a user-provided merge function, which is loaded from a shared object whose filename is specified in the environment variable <i>MTBL_MERGE_DSO</i>.</p>
<p>The user-provided merge function must have the same type as the <i>mtbl_merge_func</i> function type given above in the synopsis. The symbol name of the merge function to be loaded from the user-provided DSO will be constructed by appending &quot;_func&quot; to the string provided in the <i>MTBL_MERGE_FUNC_PREFIX</i> environment variable, which must be non-empty.</p>
<p>Additionally, two optional functions may be provided: an &quot;init&quot; function whose symbol name is &quot;_init&quot; appended to the function prefix, and a &quot;free&quot; function whose symbol name is &quot;_free&quot; appended to the function prefix. If the &quot;init&quot; function exists, it will be called at the beginning, before any calls to the merge function, and the return value from the init function will be passed as the first argument to the merge function. If the &quot;free&quot; function exists, it will be called at the end, after any calls to the merge function, and its argument will be the return value of the &quot;init&quot; function.</p>
<p>The environment variable <i>MTBL_MERGE_BLOCK_SIZE</i> may optionally be set in order to configure the MTBL block size (in bytes) of the output file.</p> <h2>OPTIONS</h2>
<p><b>-b</b> <i>SIZE</i></p>
<p>The uncompressed data block size hint for the output file, in bytes. The default value if unspecified is 8192 bytes (8 kilobytes).</p>
<p><b>-c</b> <i>COMPRESSION</i></p>
<p>The compression algorithm to use for data blocks in the output file. The default value if unspecified is <b>zlib</b>. See the <b>mtbl_info</b>(1) manpage for the list of possible compression algorithms.</p>
<p><b>-l</b> <i>LEVEL</i></p>
<p>The numeric compression level passed to the compression algorithm. The default value and valid range depend on the chosen compression algorithm.</p> <h2>SEE ALSO</h2>
<p><b>mtbl_info</b>(1), <b>mtbl_merger</b>(3)</p>
