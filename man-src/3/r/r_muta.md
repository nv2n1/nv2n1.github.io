---
title: "r_muta(3)"
name: "r_muta"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_muta/"
description: "r_muta – radare2 mutation/cryptography library"
---

<p><code>r_muta</code> – radare2 mutation/cryptography library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_muta.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The r_muta facility implements a comprehensive plugin-based framework for data transformations used across radare2. It exposes a thin, consistent API to list available plugins (hashers, encoders, ciphers, charset conversions, signature algorithms), create sessions, configure keys/IVs and stream data through plugins to produce outputs. The design focuses on reusability from other core libraries (for example, the hashing helper in `libr/muta/hash/hash.c`) so callers can treat most algorithms uniformly.</p> <h2>INITIALIZATION</h2>
<p>The context object represents the global registry of available mutation plugins. Allocate it once when you need to query or create plugin sessions, and free it after all sessions are released. <var>RMuta *</var> <code>r_muta_new</code>(<var>void</var>)</p>
<p>Creates and returns a new mutation context with bundled plugins registered.</p>
<p><var>void</var> <code>r_muta_free</code>(<var>RMuta *cry</var>)</p>
<p>Releases the context and all internal resources. Do not use a session after its parent context has been freed.</p>
<p><var>bool</var> <code>r_muta_add</code>(<var>RMuta *cry</var>, <var>RMutaPlugin *h</var>)</p>
<p>Registers a plugin into the context. Plugins provided in the tree are automatically added during context creation by `r_muta_new`.</p>
<p><var>bool</var> <code>r_muta_del</code>(<var>RMuta *cry</var>, <var>RMutaPlugin *h</var>)</p>
<p>Removes a plugin from the context's plugin list.</p>
<p><var>void</var> <code>r_muta_bind</code>(<var>RMuta *cry</var>, <var>RMutaBind *bnd</var>)</p>
<p>Binds RMuta functions to a RMutaBind structure for language bindings.</p> <h2>PLUGIN DISCOVERY</h2>
<p>The context provides functions to discover and query available plugins. <var>RMutaPlugin *</var> <code>r_muta_find</code>(<var>RMuta *cry</var>, <var>const char *algo</var>)</p>
<p>Finds a plugin by algorithm name, supports both exact name matching and implements field checking. Returns NULL if not found.</p>
<p><var>RMutaType</var> <code>r_muta_algo_type</code>(<var>RMuta *cry</var>, <var>const char *algo</var>)</p>
<p>Returns the type (hash, crypto, charset, etc.) of a specific algorithm.</p>
<p><var>bool</var> <code>r_muta_algo_supports</code>(<var>RMuta *cry</var>, <var>const char *algo</var>, <var>RMutaType type</var>)</p>
<p>Checks if an algorithm supports a specific type.</p>
<p><var>char *</var> <code>r_muta_list</code>(<var>RMuta *cry</var>, <var>RMutaType type</var>, <var>int mode</var>)</p>
<p>Returns a new string listing available plugins of `type` (for example `R_MUTA_TYPE_CRYPTO` or `R_MUTA_TYPE_HASH`). The `mode` parameter controls output format: 'j' for JSON, 'J' for JSON array, 'q' for quiet, default for verbose. The returned string must be freed by the caller.</p> <h2>SESSIONS</h2>
<p>Plugins are used via sessions. A session is an instance of a plugin (for example, an AES or a hash) and keeps per-operation state. Typical lifecycle: create session -&gt; set key/iv (if applicable) -&gt; update() -&gt; end() -&gt; get_output() -&gt; free session. <var>RMutaSession *</var> <code>r_muta_use</code>(<var>RMuta *cry</var>, <var>const char *algo</var>)</p>
<p>Creates a session for a plugin selected by name (example names: &quot;aes-ecb&quot;, &quot;aes-cbc&quot;, &quot;base64&quot;, &quot;xor&quot;, &quot;sha1&quot;). Returns NULL if the plugin is not found.</p>
<p><var>RMutaSession *</var> <code>r_muta_session_new</code>(<var>RMuta *cry</var>, <var>RMutaPlugin *cp</var>)</p>
<p>Creates a new session for a specific plugin instance.</p>
<p><var>void</var> <code>r_muta_session_free</code>(<var>RMutaSession *cj</var>)</p>
<p>Frees session state. Always call this when finished with a session to avoid leaks.</p> <h2>KEY AND IV SETUP</h2>
<p>Most symmetric ciphers require a key and many block-based modes require an IV. Set these on the session before streaming data. <var>bool</var> <code>r_muta_session_set_key</code>(<var>RMutaSession *cj</var>, <var>const ut8 *key</var>, <var>int keylen</var>, <var>int mode</var>, <var>int direction</var>)</p>
<p>Configures the cryptographic key and direction (encrypt/decrypt) for the session. Return value indicates whether the plugin accepted the key (for example invalid key size will fail).</p>
<p><var>int</var> <code>r_muta_session_get_key_size</code>(<var>RMutaSession *cj</var>)</p>
<p>Returns the key size required by the current algorithm.</p>
<p><var>bool</var> <code>r_muta_session_set_iv</code>(<var>RMutaSession *cj</var>, <var>const ut8 *iv</var>, <var>int ivlen</var>)</p>
<p>Sets the initialization vector used by block cipher modes such as CBC.</p>
<p><var>bool</var> <code>r_muta_session_set_subtype</code>(<var>RMutaSession *cj</var>, <var>const char *subtype</var>)</p>
<p>Sets a subtype for the session (used for algorithm variants).</p> <h2>PROCESSING</h2>
<p>Streaming APIs allow sending data in chunks. Use `r_muta_session_update` for intermediate chunks and `r_muta_session_end` for the last chunk; some plugins treat `end` as a way to finalize padding or state. <var>bool</var> <code>r_muta_session_update</code>(<var>RMutaSession *cj</var>, <var>const ut8 *buf</var>, <var>int len</var>)</p>
<p>Feeds `len` bytes from `buf` into the session for processing. Returns true on success.</p>
<p><var>bool</var> <code>r_muta_session_end</code>(<var>RMutaSession *cj</var>, <var>const ut8 *buf</var>, <var>int len</var>)</p>
<p>Finalizes processing. Can accept a final chunk (or `NULL, 0`) to finish and flush internal buffers.</p>
<p><var>int</var> <code>r_muta_session_append</code>(<var>RMutaSession *cj</var>, <var>const ut8 *buf</var>, <var>int len</var>)</p>
<p>Internal helper used by plugins to append produced bytes to the session output buffer. Callers usually do not need to use this directly.</p>
<p><var>ut8 *</var> <code>r_muta_session_decode_string</code>(<var>RMutaSession *cj</var>, <var>const ut8 *input</var>, <var>int len</var>, <var>RMutaDecodeCallback decode_fn</var>, <var>void *decode_ctx</var>)</p>
<p>Decodes a string using a custom decode callback function.</p> <h2>OUTPUT</h2>
<p>After the session ends (or at any point the plugin exposes output), retrieve the produced bytes with `r_muta_session_get_output`. The returned buffer is heap allocated and must be freed by the caller. <var>ut8 *</var> <code>r_muta_session_get_output</code>(<var>RMutaSession *cj</var>, <var>int *size</var>)</p>
<p>Returns a newly allocated buffer containing the processed output and sets `*size` to the buffer length. The caller is responsible for `free()`ing it.</p> <h2>HIGH-LEVEL PROCESSING</h2>
<p>For simple use cases, the library provides unified processing functions that handle session creation and cleanup automatically. <var>RMutaResult</var> <code>r_muta_process</code>(<var>RMuta *cry</var>, <var>const char *algo</var>, <var>const ut8 *data</var>, <var>int len</var>, <var>const ut8 *key</var>, <var>int key_len</var>, <var>const ut8 *iv</var>, <var>int iv_len</var>, <var>int direction</var>)</p>
<p>Unified processing function for all operations (hash, crypto, encode/decode). Returns an RMutaResult structure containing the output and metadata.</p>
<p><var>RMutaResult</var> <code>r_muta_process_simple</code>(<var>RMuta *cry</var>, <var>const char *algo</var>, <var>const ut8 *data</var>, <var>int len</var>)</p>
<p>Simple wrapper for hash and entropy operations without keys/IVs.</p>
<p><var>void</var> <code>r_muta_result_free</code>(<var>RMutaResult *res</var>)</p>
<p>Frees resources allocated in an RMutaResult structure.</p> <h2>CHARSET FUNCTIONS</h2>
<p>The library provides specialized functions for charset encoding and decoding operations. <var>int</var> <code>r_muta_charset_parse_default</code>(<var>const char *str</var>, <var>const char *end</var>, <var>char *token</var>, <var>int token_max</var>)</p>
<p>Default parser for charset tokens, handles escape sequences, UTF-8, and special tokens.</p>
<p><var>ut8 *</var> <code>r_muta_charset_decode</code>(<var>const ut8 *in</var>, <var>int in_len</var>, <var>int *out_len</var>, <var>const RMutaCharsetMap *table</var>, <var>const char *unknown_fmt</var>)</p>
<p>Decodes binary data to UTF-8 using a charset mapping table.</p>
<p><var>ut8 *</var> <code>r_muta_charset_encode</code>(<var>const ut8 *in</var>, <var>int in_len</var>, <var>int *out_len</var>, <var>const RMutaCharsetMap *table</var>, <var>RMutaCharsetParserFn parser</var>)</p>
<p>Encodes UTF-8 data to binary using a charset mapping table.</p>
<p><var>ut8 *</var> <code>r_muta_charset_encode_ex</code>(<var>const ut8 *in</var>, <var>int in_len</var>, <var>int *out_len</var>, <var>const RMutaCharsetMap *table</var>, <var>RMutaCharsetParserFn parser</var>, <var>ut8 unknown_byte</var>)</p>
<p>Extended version of charset encode with custom unknown byte handling.</p>
<p><var>bool</var> <code>r_muta_charset_stub_update</code>(<var>RMutaSession *cj</var>, <var>const ut8 *b</var>, <var>int l</var>)</p>
<p>Stub update function that simply appends data to output.</p>
<p><var>bool</var> <code>r_muta_charset_stub_end</code>(<var>RMutaSession *cj</var>, <var>const ut8 *b</var>, <var>int l</var>)</p>
<p>Stub end function that calls the stub update function.</p>
<p><var>bool</var> <code>r_muta_charset_tr_update</code>(<var>RMutaSession *cj</var>, <var>const ut8 *buf</var>, <var>int len</var>, <var>const ut8 tr[256]</var>)</p>
<p>Translation table update function for simple charset transformations.</p> <h2>CRYPTOGRAPHIC FUNCTIONS</h2>
<p>Specialized cryptographic functions for specific algorithms. <var>void</var> <code>r_muta_ed25519_keypair</code>(<var>const ut8 *seed</var>, <var>ut8 *privkey</var>, <var>ut8 *pubkey</var>)</p>
<p>Generates Ed25519 keypair from a 32-byte seed.</p> <h2>DATA STRUCTURES</h2> <h3>RMutaType Enum</h3>
<p>Enumeration of plugin types:</p>
<dl> 
<dt>R_MUTA_TYPE_HASH</dt> 
<dd>Hash algorithms (MD5, SHA family, CRC, etc.)</dd> 
<dt>R_MUTA_TYPE_BASE</dt> 
<dd>Base encoding algorithms (Base64, Base91, Bech32)</dd> 
<dt>R_MUTA_TYPE_CRYPTO</dt> 
<dd>Symmetric ciphers (AES, DES, Blowfish, etc.)</dd> 
<dt>R_MUTA_TYPE_SIGN</dt> 
<dd>Signature algorithms (Ed25519)</dd> 
<dt>R_MUTA_TYPE_CHARSET</dt> 
<dd>Charset conversions (ASCII, international charsets)</dd> 
<dt>R_MUTA_TYPE_ALL</dt> 
<dd>Special value to match all plugin types</dd>
</dl> <h3>RMutaResult Structure</h3>
<p>Result structure returned by high-level processing functions:</p> <pre>typedef struct r_muta_result_t {
    ut8 *output;          // binary output
    int output_len;       // length of output
    int output_size;      // allocated size of output buffer
    double entropy;       // entropy value
    char *hex;            // hex-encoded output
    bool success;         // operation succeeded
    bool text_output;     // output is text, not binary
} RMutaResult;</pre> <h3>Operation Constants</h3>
<dl> 
<dt>R_MUTA_OP_NONE</dt> 
<dd>No operation specified</dd> 
<dt>R_MUTA_OP_HASH</dt> 
<dd>Hash operation</dd> 
<dt>R_MUTA_OP_DECRYPT</dt> 
<dd>Decryption operation</dd> 
<dt>R_MUTA_OP_ENCRYPT</dt> 
<dd>Encryption operation</dd>
</dl> <h2>MODES AND DIRECTIONS</h2>
<p>Plugins accept modes and directions to control behavior; common values are `R_CRYPTO_DIR_ENCRYPT` and `R_CRYPTO_DIR_DECRYPT`. Modes cover block cipher modes such as ECB, CBC, OFB, and CFB. Choose the direction consistently when calling `r_muta_session_set_key`.</p> <h2>ALGORITHMS</h2>
<p>A comprehensive set of built-in plugins is available:</p>
<dl> 
<dt>Hash</dt> 
<dd>MD5, SHA family (SHA1, SHA224, SHA256, SHA384, SHA512), CRC variants, entropy calculations, ssdeep, strhash, fletcher</dd> 
<dt>Crypto</dt> 
<dd>AES (ECB, CBC, WRAP), DES, Blowfish, Serpent, SM4, XOR, RC algorithms</dd> 
<dt>Base Encoding</dt> 
<dd>Base64, Base91, Bech32, punycode</dd> 
<dt>Signature</dt> 
<dd>Ed25519 digital signatures</dd> 
<dt>Charset</dt> 
<dd>ASCII, various international charsets (Arabic ISO/Windows, Cyrillic ISO/Windows, Greek ISO/Windows, Hebrew ISO/Windows, Asian charsets like JIS7, Hiragana, Katakana), gaming charsets (Pokemon, Pokemon Red)</dd> 
<dt>Transformations</dt> 
<dd>ROT, ROL, ROR, ADD, translation tables</dd>
</dl><p>Use `r_muta_list()` to discover what is available in the running build.</p><h2>EXAMPLES</h2>
<p>This section shows idiomatic, real-world usages of the API. The first example demonstrates how `libr/muta/hash/hash.c` uses r_muta to implement algorithm-agnostic hashing.</p> <pre>/* Example: computing a hash using a plugin when available
 * See: libr/muta/hash/hash.c
 */
RMuta *cry = r_muta_new();
RMutaSession *cj = r_muta_use (cry, name); // name like &quot;sha1&quot; or &quot;md5&quot;
int digest_size = 0;
if (cj &amp;&amp; cj-&gt;h-&gt;type == R_MUTA_TYPE_HASH) {
    r_muta_session_update (cj, data, len);
    ut8 *result = r_muta_session_get_output (cj, &amp;digest_size);
    if (result) {
        memcpy (ctx-&gt;digest, result, digest_size);
        free (result);
    }
} else {
    /* fallback to internal r_hash implementation */
}
r_muta_session_free (cj);
r_muta_free (cry);</pre> <p>The AES example below follows the lifecycle for a cipher plugin, showing key and IV setup, streaming update and finalization.</p> <pre>RMuta *cry = r_muta_new();
RMutaSession *s = r_muta_use (cry, &quot;aes-cbc&quot;);
if (!s) { /* handle error */ }
// Set a 128/192/256-bit key; direction is R_CRYPTO_DIR_ENCRYPT
ut8 key[16] = { /* ... */ };
ut8 iv[16]  = { /* ... */ };
if (!r_muta_session_set_key (s, key, sizeof key, R_CRYPTO_MODE_CBC, R_CRYPTO_DIR_ENCRYPT)) {
    /* invalid key or plugin refused */
}
if (!r_muta_session_set_iv (s, iv, sizeof iv)) {
    /* invalid iv */
}
// Stream plaintext
r_muta_session_update (s, plaintext, plaintext_len);
// Finalize and flush
r_muta_session_end (s, NULL, 0);
int outlen = 0;
ut8 *cipher = r_muta_session_get_output (s, &amp;outlen);
// use cipher, then free
free (cipher);
r_muta_session_free (s);
r_muta_free (cry);</pre> <p>Simpler transformations, such as base64 or xor, follow the same session API; set_key may be a no-op for stateless encoders. The XOR plugin demonstrates setting a small repeating key and streaming the buffer.</p> <pre>RMuta *cry = r_muta_new();
RMutaSession *s = r_muta_use (cry, &quot;xor&quot;);
ut8 key[4] = {0x41, 0x42, 0x43, 0x44};
r_muta_session_set_key (s, key, 4, 0, R_CRYPTO_DIR_ENCRYPT);
r_muta_session_update (s, data, len);
r_muta_session_end (s, NULL, 0);
int outlen = 0;
ut8 *out = r_muta_session_get_output (s, &amp;outlen);
free (out);
r_muta_session_free (s);
r_muta_free (cry);</pre> <p>For simple one-shot operations, the high-level processing functions provide a more convenient API:</p> <pre>RMuta *cry = r_muta_new();
RMutaResult result = r_muta_process_simple (cry, &quot;sha256&quot;, data, len);
if (result.success) {
    printf(&quot;Hash: %s\n&quot;, result.hex);
    free (result.output);
    free (result.hex);
}
r_muta_free (cry);</pre> <p>Charset encoding example for converting UTF-8 to a specific charset:</p> <pre>RMuta *cry = r_muta_new();
RMutaSession *s = r_muta_use (cry, &quot;charset-ascii&quot;);
if (s) {
    r_muta_session_update (s, utf8_text, utf8_len);
    r_muta_session_end (s, NULL, 0);
    int outlen = 0;
    ut8 *ascii = r_muta_session_get_output (s, &amp;outlen);
    // use ascii output
    free (ascii);
    r_muta_session_free (s);
}
r_muta_free (cry);</pre> <h2>NOTES</h2>
<p>Plugins follow a vtable pattern: `RMutaPlugin` exposes callbacks such as `set_key`, `update`, `end` and `get_key_size`. Callers should: - Create a single `RMuta` context per scope and reuse it for multiple sessions. - Always call `r_muta_session_free` after finishing with a session. - Free the buffer returned by `r_muta_session_get_output`. - For high-level one-shot operations, prefer `r_muta_process()` or `r_muta_process_simple()` over manual session management. - The library supports a wide variety of algorithms including modern ciphers (AES, Serpent, SM4), classical ciphers (DES, Blowfish), hash functions (SHA family, MD5, CRC), base encodings (Base64, Base91, Bech32), signature algorithms (Ed25519), and extensive charset support including international and gaming charsets.</p> <h2>SEE ALSO</h2>
<p>r_hash(3)</p>
