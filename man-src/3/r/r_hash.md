---
title: "r_hash(3)"
name: "r_hash"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_hash/"
description: "r_hash – Hashing and checksum library for radare2"
---

<p><code>r_hash</code> – Hashing and checksum library for radare2</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_hash.h&gt;
RHash *
r_hash_new(bool rst, ut64 flags);
void
r_hash_free(RHash *ctx);</code></pre><p>The following are representative function prototypes used throughout the library and examples in this manual page; more prototypes are provided in the header.</p><h2>DESCRIPTION</h2>
<p>The <code>r_hash</code> library implements many common hashing and checksum primitives (MD4/MD5/SHA family, CRCs, Adler, SipHash, xxHash, ssdeep, etc.), plus analysis helpers such as entropy and hamming distance.</p>
<p>The main structure is <var>struct r_hash_t</var>, which stores intermediate contexts for several algorithms and an aligned digest buffer.</p> <h2>INITIALIZATION</h2>
<p>Initialization and cleanup functions handle allocation and freeing of a hash context. The `rst` argument controls whether the context is reset between operations and `flags` selects which algorithms to prepare. <var>RHash *</var> <code>r_hash_new</code>(<var>bool rst</var>, <var>ut64 flags</var>) <var>void</var> <code>r_hash_free</code>(<var>RHash *ctx</var>)</p>
<p>Typical usage in applications: create a context once with the algorithms you need (for example `R_HASH_MD5 | R_HASH_SHA256`) and reuse it for multiple inputs to avoid repeated allocations, calling `r_hash_free` when done.</p> <h2>CORE OPERATIONS</h2>
<p>Core single-shot and multi-algorithm operations compute digests and expose helpers to map names and sizes. <var>ut8 *</var> <code>r_hash_do_md5</code>(<var>RHash *ctx</var>, <var>const ut8 *input</var>, <var>int len</var>) <var>ut8 *</var> <code>r_hash_do_sha1</code>(<var>RHash *ctx</var>, <var>const ut8 *input</var>, <var>int len</var>) <var>ut8 *</var> <code>r_hash_do_sha256</code>(<var>RHash *ctx</var>, <var>const ut8 *input</var>, <var>int len</var>) <var>int</var> <code>r_hash_calculate</code>(<var>RHash *ctx</var>, <var>ut64 algobit</var>, <var>const ut8 *input</var>, <var>int len</var>) <var>const char *</var> <code>r_hash_name</code>(<var>ut64 bit</var>) <var>int</var> <code>r_hash_size</code>(<var>ut64 bit</var>) <var>char *</var> <code>r_hash_tostring</code>(<var>RHash *ctx</var>, <var>const char *name</var>, <var>const ut8 *data</var>, <var>int len</var>)</p>
<p>Use `r_hash_calculate` when you want to compute several algorithms into the context's `digest` buffer at once; it returns the digest size in bytes for the requested algorithm bit. Use `r_hash_name` and `r_hash_size` to print properly sized hex dumps.</p> <h2>CHECKSUMS AND ANALYSIS</h2>
<p>The library provides many lightweight checksum and analysis helpers useful when scanning binary buffers or computing features for heuristics (entropy, parity, xor, Adler32, xxhash, ssdeep fingerprinting, etc.). <var>ut32</var> <code>r_hash_adler32</code>(<var>const ut8 *buf</var>, <var>int len</var>) <var>ut32</var> <code>r_hash_xxhash</code>(<var>const ut8 *buf</var>, <var>ut64 len</var>) <var>ut8</var> <code>r_hash_xor</code>(<var>const ut8 *b</var>, <var>ut64 len</var>) <var>double</var> <code>r_hash_entropy</code>(<var>const ut8 *data</var>, <var>ut64 len</var>) <var>char *</var> <code>r_hash_ssdeep</code>(<var>const ut8 *buf</var>, <var>size_t len</var>)</p>
<p>In radare2, these helpers are used for file heuristics (for example computing entropy to detect packed or compressed regions) and for concise diagnostics (e.g., showing a `ssdeep` fuzzy hash for similarity). `r_hash_entropy_fraction` returns a normalized value [0..1] used by UI code.</p> <h2>ADVANCED / INCREMENTAL USAGE</h2>
<p>For streaming or incremental hashing (hashing a large file chunk-by-chunk), the library exposes begin/end primitives and `r_hash_do_spice` for repeated re-hashing with a seed (used by `rahash2` to perform iterative strengthening). <var>void</var> <code>r_hash_do_begin</code>(<var>RHash *ctx</var>, <var>ut64 flags</var>) <var>void</var> <code>r_hash_do_end</code>(<var>RHash *ctx</var>, <var>ut64 flags</var>) <var>void</var> <code>r_hash_do_spice</code>(<var>RHash *ctx</var>, <var>ut64 algo</var>, <var>int loops</var>, <var>RHashSeed *seed</var>) <var>ut8 *</var> <code>r_hash_do_hmac_sha256</code>(<var>RHash *ctx</var>, <var>const ut8 *input</var>, <var>int len</var>, <var>const ut8 *key</var>, <var>int klen</var>)</p>
<p>A common pattern (see `rahash2` and `r_hash` usage in `libr/main/rahash2.c`) is:</p> <pre>r_hash_do_begin (ctx, R_HASH_SHA256);
// feed chunks with r_hash_calculate or algorithm-specific functions
r_hash_calculate (ctx, R_HASH_SHA256, chunk, chunk_len);
r_hash_do_end (ctx, R_HASH_SHA256);
// result is in ctx-&gt;digest</pre> <p>When you need to perform key-based MACs, use `r_hash_do_hmac_sha256` to obtain the HMAC-SHA256 digest in a single call.</p> <h2>PRACTICAL EXAMPLES</h2>
<p>The examples below show real-life usage patterns found in `libr/main/rahash2.c`, `libr/core/cbin.c` and `libr/core/cmd_print.inc.c`.</p>
<p>Example: compute chunked hashes of a file (adapted from `rahash2`):</p> <pre>// open file and create ctx with the chosen algorithm bit
RHash *ctx = r_hash_new (true, R_HASH_SHA256);
// incremental mode: begin, feed chunks, end
r_hash_do_begin (ctx, R_HASH_SHA256);
for (offset = 0; offset &lt; file_size; offset += block_size) {
    int len = MIN (block_size, file_size - offset);
    r_io_pread_at (io, offset, buf, len); // read into buf
    r_hash_calculate (ctx, R_HASH_SHA256, buf, len);
}
r_hash_do_end (ctx, R_HASH_SHA256);
// ctx-&gt;digest contains the SHA-256 result (32 bytes)
char *s = r_hash_tostring (ctx, &quot;sha256&quot;, ctx-&gt;digest, 32);
printf (&quot;sha256: %s0, s);
free (s);
r_hash_free (ctx);</pre> <p>Example: compute entropy and display as a 0..255 value (used by `cmd_print`):</p> <pre>double ent = r_hash_entropy_fraction (data, data_size);
ut8 visual = (ut8)(ent * 255);
printf (&quot;entropy_frac=%.3f, visual=%u0, ent, visual);</pre> <p>Example: compare a computed digest against an expected one (pattern from `rahash2`):</p> <pre>RHash *ctx = r_hash_new (true, R_HASH_MD5);
r_hash_calculate (ctx, R_HASH_MD5, buf, len);
if (!memcmp (ctx-&gt;digest, expected_digest, 16)) {
    puts (&quot;match&quot;);
} else {
    puts (&quot;mismatch&quot;);
}
r_hash_free (ctx);</pre> <p>Example: produce a `ssdeep` fuzzy hash string for a buffer:</p> <pre>char *fuzzy = r_hash_ssdeep (buf, len);
if (fuzzy) {
    printf (&quot;ssdeep: %s0, fuzzy);
    free (fuzzy);
}</pre> <h2>NOTES</h2>
<p>Function names and bitmasks are declared in `libr/include/r_hash.h`. Pick the exact algorithm using `r_hash_name_to_bits`/`r_hash_name` helpers when mapping user strings to bit flags.</p>
<p>Many radare2 internal users create a single `RHash` and call `r_hash_calculate` repeatedly; prefer incremental `do_begin`/`do_end` when hashing very large streams to avoid copying large buffers into memory.</p> <h2>SEE ALSO</h2>
<p>r_bin(3), r_core(3), r_util(3)</p>
