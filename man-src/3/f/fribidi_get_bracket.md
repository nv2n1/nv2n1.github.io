---

title: "fribidi_get_bracket(3)"
name: "fribidi_get_bracket"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fribidi_get_bracket/"
description: "fribidi_get_bracket – get bracketed character"
---

<p>fribidi_get_bracket – get bracketed character</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fribidi.h&gt;
FriBidiBracketType fribidi_get_bracket(FriBidiChar ch);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>FriBidiChar ch</b></dt> 
<dd>Input character.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function finds the bracketed equivalent of a character as defined in the file BidiBrackets.txt of the Unicode Character Database available at http://www.unicode.org/Public/UNIDATA/BidiBrackets.txt.</p>
<p>If the input character is a declared as a brackets character in the Unicode standard and has a bracketed equivalent. The matching bracketed character is put in the output, otherwise the input character itself is put.</p> <h2>RETURNS</h2>
<p>The bracket type of the character. Use the FRIBIDI_IS_BRACKET(FriBidiBracketType) to test if it is a valid property.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-fribidi_shape_arabic/">fribidi_shape_arabic</a>(3), <a href="/docs/linux/man/3-fribidi_get_par_direction/">fribidi_get_par_direction</a>(3), <a href="/docs/linux/man/3-fribidi_get_par_embedding_levels_ex/">fribidi_get_par_embedding_levels_ex</a>(3), <a href="/docs/linux/man/3-fribidi_reorder_line/">fribidi_reorder_line</a>(3), <a href="/docs/linux/man/3-fribidi_get_bidi_type/">fribidi_get_bidi_type</a>(3), <a href="/docs/linux/man/3-fribidi_get_bidi_types/">fribidi_get_bidi_types</a>(3), <a href="/docs/linux/man/3-fribidi_get_bidi_type_name/">fribidi_get_bidi_type_name</a>(3), <a href="/docs/linux/man/3-fribidi_debug_status/">fribidi_debug_status</a>(3), <a href="/docs/linux/man/3-fribidi_set_debug/">fribidi_set_debug</a>(3), <a href="/docs/linux/man/3-fribidi_charset_to_unicode/">fribidi_charset_to_unicode</a>(3), <a href="/docs/linux/man/3-fribidi_unicode_to_charset/">fribidi_unicode_to_charset</a>(3), <a href="/docs/linux/man/3-fribidi_parse_charset/">fribidi_parse_charset</a>(3), <a href="/docs/linux/man/3-fribidi_mirroring_status/">fribidi_mirroring_status</a>(3), <a href="/docs/linux/man/3-fribidi_set_mirroring/">fribidi_set_mirroring</a>(3), <a href="/docs/linux/man/3-fribidi_reorder_nsm_status/">fribidi_reorder_nsm_status</a>(3), <a href="/docs/linux/man/3-fribidi_set_reorder_nsm/">fribidi_set_reorder_nsm</a>(3), <a href="/docs/linux/man/3-fribidi_log2vis_get_embedding_levels/">fribidi_log2vis_get_embedding_levels</a>(3), <a href="/docs/linux/man/3-fribidi_get_type/">fribidi_get_type</a>(3), <a href="/docs/linux/man/3-fribidi_get_type_internal/">fribidi_get_type_internal</a>(3), <a href="/docs/linux/man/3-fribidi_get_par_embedding_levels/">fribidi_get_par_embedding_levels</a>(3), <a href="/docs/linux/man/3-fribidi_join_arabic/">fribidi_join_arabic</a>(3), <a href="/docs/linux/man/3-fribidi_get_joining_type/">fribidi_get_joining_type</a>(3), <a href="/docs/linux/man/3-fribidi_get_joining_types/">fribidi_get_joining_types</a>(3), <a href="/docs/linux/man/3-fribidi_get_joining_type_name/">fribidi_get_joining_type_name</a>(3), <a href="/docs/linux/man/3-fribidi_get_mirror_char/">fribidi_get_mirror_char</a>(3), <a href="/docs/linux/man/3-fribidi_shape_mirroring/">fribidi_shape_mirroring</a>(3), <a href="/docs/linux/man/3-fribidi_get_bracket_types/">fribidi_get_bracket_types</a>(3), <a href="/docs/linux/man/3-fribidi_shape/">fribidi_shape</a>(3), <a href="/docs/linux/man/3-fribidi_remove_bidi_marks/">fribidi_remove_bidi_marks</a>(3), <a href="/docs/linux/man/3-fribidi_log2vis/">fribidi_log2vis</a>(3)</p>
