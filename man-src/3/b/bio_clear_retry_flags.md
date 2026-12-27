---
title: "BIO_clear_retry_flags(3)"
name: "bio_clear_retry_flags"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_clear_retry_flags/"
description: "BIO_set_flags, BIO_clear_flags, BIO_test_flags, BIO_get_flags, BIO_set_retry_read, BIO_set_retry_write, BIO_set_retry_special, BIO_clear_retry_flags, BIO_get_retry_flags – manipulate and interpret BIO flags"
---

<p>BIO_set_flags, BIO_clear_flags, BIO_test_flags, BIO_get_flags, BIO_set_retry_read, BIO_set_retry_write, BIO_set_retry_special, BIO_clear_retry_flags, BIO_get_retry_flags – manipulate and interpret BIO flags</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 void BIO_set_flags(BIO *b, int flags);
 void BIO_clear_flags(BIO *b, int flags);
 int  BIO_test_flags(const BIO *b, int flags);
 int  BIO_get_flags(const BIO *b);
 void BIO_set_retry_read(BIO *b);
 void BIO_set_retry_write(BIO *b);
 void BIO_set_retry_special(BIO *b);
 void BIO_clear_retry_flags(BIO *b);
 int  BIO_get_retry_flags(BIO *b);</code></pre><h2>DESCRIPTION</h2>
<p>A <b>BIO</b> has an internal set of bit flags that describe its state. These functions and macros are used primarily by <b>BIO</b> implementations and by code that builds <b>BIO</b> chains to manipulate those flags.</p>
<p><b>BIO_set_flags()</b> sets the bits given in <i>flags</i> in the <b>BIO</b> <i>b</i>. Any bits already set in the <b>BIO</b>'s flag word remain set.</p>
<p><b>BIO_clear_flags()</b> clears the bits given in <i>flags</i> from the <b>BIO</b> <i>b</i>. Any other bits in the flag word are left unchanged.</p>
<p><b>BIO_test_flags()</b> tests the bits given in <i>flags</i> in the <b>BIO</b> <i>b</i> and returns a nonzero value if any of them are currently set and zero otherwise.</p>
<p><b>BIO_get_flags()</b> returns the current flag word from the <b>BIO</b> <i>b</i>. This is equivalent to testing for all bits and returning the result.</p>
<p>The following convenience macros are built on top of these primitives and are used to maintain the retry state of a BIO:</p>
<p><b>BIO_set_retry_read()</b> marks the <b>BIO</b> <i>b</i> as being in a retryable state by setting the <b>BIO_FLAGS_SHOULD_RETRY</b> flag. In addition, it sets the <b>BIO_FLAGS_READ</b> flag to indicate that the retry condition is associated with a read operation.</p>
<p><b>BIO_set_retry_write()</b> marks the <b>BIO</b> <i>b</i> as being in a retryable state by setting the <b>BIO_FLAGS_SHOULD_RETRY</b> flag. In addition, it sets the <b>BIO_FLAGS_WRITE</b> flag to indicate that the retry condition is associated with a write operation.</p>
<p><b>BIO_set_retry_special()</b> marks the <b>BIO</b> <i>b</i> as being in a retryable state by setting the <b>BIO_FLAGS_SHOULD_RETRY</b> flag. In addition, it sets the <b>BIO_FLAGS_IO_SPECIAL</b> flag to indicate that the retry condition is associated with a read operation some &quot;special&quot; condition. The precise meaning of this condition depends on the <b>BIO</b> type.</p>
<p><b>BIO_clear_retry_flags()</b> clears all retry-related bits from <i>b</i>, i.e. <b>BIO_FLAGS_READ</b>, <b>BIO_FLAGS_WRITE</b>, <b>BIO_FLAGS_IO_SPECIAL</b>, and <b>BIO_FLAGS_SHOULD_RETRY</b>.</p>
<p><b>BIO_get_retry_flags()</b> returns retry-related bits that are currently set in <i>b</i>. The result is a subset of <b>BIO_FLAGS_RWS|BIO_FLAGS_SHOULD_RETRY</b>.</p>
<p>The retry bits are interpreted by the higher level macros <b>BIO_should_read()</b>, <b>BIO_should_write()</b>, <b>BIO_should_io_special()</b>, <b>BIO_retry_type()</b> and <b>BIO_should_retry()</b>, as documented in <b>BIO_should_retry</b>(3). Application code will typically use those macros rather than manipulate the underlying flags directly.</p>
<p>The following flag bits are currently defined for use with <b>BIO_set_flags()</b>, <b>BIO_clear_flags()</b> and <b>BIO_test_flags()</b>:</p>
<dl> 
<dt><b>BIO_FLAGS_READ</b></dt> 
<dd>The last I/O operation should be retried when the <b>BIO</b> becomes readable. This flag is normally set by the <b>BIO</b> implementation via <b>BIO_set_retry_read()</b> after a failed read operation.</dd> 
<dt><b>BIO_FLAGS_WRITE</b></dt> 
<dd>The last I/O operation should be retried when the <b>BIO</b> becomes writable. This flag is normally set by the <b>BIO</b> implementation via <b>BIO_set_retry_write()</b> after a failed write operation.</dd> 
<dt><b>BIO_FLAGS_IO_SPECIAL</b></dt> 
<dd>The last I/O operation should be retried when some &quot;special&quot; condition becomes true. The precise meaning of this condition depends on the <b>BIO</b> type and is usually obtained via <b>BIO_get_retry_BIO()</b> and <b>BIO_get_retry_reason()</b> as described in <b>BIO_should_retry</b>(3). This flag is normally set by the <b>BIO</b> implementation via <b>BIO_set_retry_special()</b>.</dd> 
<dt><b>BIO_FLAGS_RWS</b></dt> 
<dd>The bitwise OR of <b>BIO_FLAGS_READ</b>, <b>BIO_FLAGS_WRITE</b> and <b>BIO_FLAGS_IO_SPECIAL</b>. This mask is used when clearing or extracting the retry-direction bits.</dd> 
<dt><b>BIO_FLAGS_SHOULD_RETRY</b></dt> 
<dd>Set if the last I/O operation on the <b>BIO</b> should be retried at a later time. If this bit is not set then the condition is treated as an error. This flag is normally set by the <b>BIO</b> implementation.</dd>
</dl>
<p>The following flag can be used only with the <b>base64 encoding BIO</b>. The result of using this flag with other BIOs is unpredictable.</p>
<dl> 
<dt><b>BIO_FLAGS_BASE64_NO_NL</b></dt> 
<dd>When set on a base64 filter <b>BIO</b> this flag disables the generation of newline characters in the encoded output and causes newlines to be ignored in the input. See also <b>BIO_f_base64</b>(3). The flag has no effect on any other built-in <b>BIO</b> types.</dd>
</dl>
<p>The following flags can be used only with the <b>memory buffer BIO</b> and <b>secure memory buffer BIO</b>. The result of using these flags with other BIOs is unpredictable.</p>
<dl> 
<dt><b>BIO_FLAGS_MEM_RDONLY</b></dt> 
<dd>When set on a memory <b>BIO</b> this flag indicates that the underlying buffer is read only. Attempts to write to such a <b>BIO</b> will fail. The flag has no effect on any other built-in <b>BIO</b> types.</dd> 
<dt><b>BIO_FLAGS_NONCLEAR_RST</b></dt> 
<dd>On a memory <b>BIO</b> this flag modifies the behaviour of <b>BIO_reset()</b>. When it is set, resetting the <b>BIO</b> does not clear the underlying buffer but only resets the current read position. The flag has no effect on any other built-in <b>BIO</b> types.</dd> 
<dt><b>BIO_FLAGS_IN_EOF</b></dt> 
<dd>This flag is for internal use only. It should not be used outside BIO implementations.</dd>
</dl>
<p>A range of additional flag values is reserved for internal use by OpenSSL to track kernel TLS (KTLS) state. This range and the corresponding flag macros are not part of the public API and must not be used by applications.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_get_flags()</b> returns a bit mask of the flags currently set on the <b>BIO</b>.</p>
<p><b>BIO_test_flags()</b> returns a bit mask consisting of those flags from the argument that are currently set in the <b>BIO</b>. Consequently, it returns a nonzero value if and only if at least one of the requested flags is set.</p>
<p><b>BIO_get_retry_flags()</b> returns a bit mask consisting of those flags from <b>BIO_FLAGS_READ</b>, <b>BIO_FLAGS_WRITE</b>, <b>BIO_FLAGS_IO_SPECIAL</b>, and <b>BIO_FLAGS_SHOULD_RETRY</b> that are currently set in the <i>BIO</i>.</p> <h2>NOTES</h2>
<p>Ordinary application code will rarely need to call <b>BIO_set_flags()</b>, <b>BIO_clear_flags()</b> or <b>BIO_test_flags()</b> directly. They are intended for <b>BIO</b> implementations and for code that forwards retry state from one <b>BIO</b> in a chain to another. After a failed I/O operation, applications should normally use <b>BIO_should_retry()</b> and related macros as described in <b>BIO_should_retry</b>(3) instead of inspecting the flags directly.</p>
<p>These functions and macros are not thread-safe. If a single <b>BIO</b> is accessed from multiple threads, the caller must provide appropriate external synchronisation.</p> <h2>SEE ALSO</h2>
<p><b>BIO_should_retry</b>(3), <b>BIO_f_base64</b>(3), <b>bio</b>(7)</p> <h2>HISTORY</h2>
<p>The functions and macros described here have been available in OpenSSL since at least 1.1.0 (<b>BIO_FLAGS_IN_EOF</b> since 1.1.1).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2025-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
