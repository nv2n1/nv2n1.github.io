---
title: "caca_utf32_is_fullwidth(3)"
name: "caca_utf32_is_fullwidth"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_utf32_is_fullwidth/"
description: "caca_charset – libcaca character set conversions"
---

<p>caca_charset – libcaca character set conversions</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca primitives drawing</p><h3>Functions</h3><pre><code>__extern uint32_t caca_utf8_to_utf32 (char const *, size_t *)
Convert a UTF-8 character to UTF-32. __extern size_t caca_utf32_to_utf8 (char *, uint32_t)
Convert a UTF-32 character to UTF-8. __extern uint8_t caca_utf32_to_cp437 (uint32_t)
Convert a UTF-32 character to CP437. __extern uint32_t caca_cp437_to_utf32 (uint8_t)
Convert a CP437 character to UTF-32. __extern char caca_utf32_to_ascii (uint32_t)
Convert a UTF-32 character to ASCII. __extern int caca_utf32_is_fullwidth (uint32_t)
Tell whether a UTF-32 character is fullwidth.</code></pre><h2>Detailed Description</h2>
<p>These functions perform conversions between usual character sets.</p> <h2>Function Documentation</h2> <h3>__extern uint32_t caca_utf8_to_utf32 (char const * s, size_t * bytes)</h3>
<p>Convert a UTF-8 character read from a string and return its value in the UTF-32 character set. If the second argument is not null, the total number of read bytes is written in it.</p>

<p>If a null byte was reached before the expected end of the UTF-8 sequence, this function returns zero and the number of read bytes is set to zero.</p>

<p>This function never fails, but its behaviour with illegal UTF-8 sequences is undefined.</p>

<p><b>Parameters</b></p>
<p><i>s</i> A string containing the UTF-8 character.
<br/>
<i>bytes</i> A pointer to a size_t to store the number of bytes in the character, or NULL.</p>
<p><b>Returns</b></p>
<p>The corresponding UTF-32 character, or zero if the character is incomplete.</p>
<p>Referenced by <b>caca_put_str()</b>.</p> <h3>__extern size_t caca_utf32_to_utf8 (char * buf, uint32_t ch)</h3>
<p>Convert a UTF-32 character read from a string and write its value in the UTF-8 character set into the given buffer.</p>

<p>This function never fails, but its behaviour with illegal UTF-32 characters is undefined.</p>

<p><b>Parameters</b></p>
<p><i>buf</i> A pointer to a character buffer where the UTF-8 sequence will be written.
<br/>
<i>ch</i> The UTF-32 character.</p>
<p><b>Returns</b></p>
<p>The number of bytes written.</p> <h3>__extern uint8_t caca_utf32_to_cp437 (uint32_t ch)</h3>
<p>Convert a UTF-32 character read from a string and return its value in the CP437 character set, or &quot;?&quot; if the character has no equivalent.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>ch</i> The UTF-32 character.</p>
<p><b>Returns</b></p>
<p>The corresponding CP437 character, or &quot;?&quot; if not representable.</p> <h3>__extern uint32_t caca_cp437_to_utf32 (uint8_t ch)</h3>
<p>Convert a CP437 character read from a string and return its value in the UTF-32 character set, or zero if the character is a CP437 control character.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>ch</i> The CP437 character.</p>
<p><b>Returns</b></p>
<p>The corresponding UTF-32 character, or zero if not representable.</p> <h3>__extern char caca_utf32_to_ascii (uint32_t ch)</h3>
<p>Convert a UTF-32 character into an ASCII character. When no equivalent exists, a graphically close equivalent is sought.</p>

<p>This function never fails, but its behaviour with illegal UTF-32 characters is undefined.</p>

<p><b>Parameters</b></p>
<p><i>ch</i> The UTF-32 character.</p>
<p><b>Returns</b></p>
<p>The corresponding ASCII character, or a graphically close equivalent if found, or &quot;?&quot; if not representable.</p> <h3>__extern int caca_utf32_is_fullwidth (uint32_t ch)</h3>
<p>Check whether the given UTF-32 character should be printed at twice the normal width (fullwidth characters). If the character is unknown or if its status cannot be decided, it is treated as a standard-width character.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>ch</i> The UTF-32 character.</p>
<p><b>Returns</b></p>
<p>1 if the character is fullwidth, 0 otherwise.</p>
<p>Referenced by <b>caca_put_char()</b>, and <b>caca_put_str()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
