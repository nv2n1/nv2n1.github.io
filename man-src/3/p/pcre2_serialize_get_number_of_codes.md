---
title: "pcre2_serialize_get_number_of_codes(3)"
name: "pcre2_serialize_get_number_of_codes"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_serialize_get_number_of_codes/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int32_t pcre2_serialize_get_number_of_codes(const uint8_t *bytes);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>bytes</i> argument must point to a serialized byte stream that was originally created by <b>pcre2_serialize_encode()</b> (though it may have been saved on disc or elsewhere in the meantime). The function returns the number of serialized patterns in the byte stream, or one of the following negative error codes:</p>
<p> <br/> PCRE2_ERROR_BADMAGIC mismatch of id bytes in <i>bytes</i> <br/> PCRE2_ERROR_BADMODE mismatch of variable unit size or PCRE version <br/> PCRE2_ERROR_NULL the argument is NULL</p>
<p>PCRE2_ERROR_BADMAGIC may mean that the data is corrupt, or that it was compiled on a system with different endianness.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the serialization functions in the <b>pcre2serialize</b> page.</p>
