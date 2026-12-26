---

title: "fribidi_get_type_internal(3)"
name: "fribidi_get_type_internal"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fribidi_get_type_internal/"
description: "fribidi_get_type_internal – get character bidi type"
---

<p>fribidi_get_type_internal – get character bidi type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fribidi.h&gt;
FriBidiCharType fribidi_get_type_internal(FriBidiChar ch);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>FriBidiChar ch</b></dt> 
<dd>Input character.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Deprecated. Replaced by fribidi_get_bidi_type.</p> <h2>RETURNS</h2>
<p>Since there are 23 possible values for a <b>FriBidiCharType</b>, they are not all listed here.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-fribidi_shape_arabic/">fribidi_shape_arabic</a>(3), <a href="/docs/linux/man/3-fribidi_get_par_direction/">fribidi_get_par_direction</a>(3), <a href="/docs/linux/man/3-fribidi_get_par_embedding_levels_ex/">fribidi_get_par_embedding_levels_ex</a>(3), <a href="/docs/linux/man/3-fribidi_reorder_line/">fribidi_reorder_line</a>(3), <a href="/docs/linux/man/3-fribidi_get_bidi_type/">fribidi_get_bidi_type</a>(3), <a href="/docs/linux/man/3-fribidi_get_bidi_types/">fribidi_get_bidi_types</a>(3), <a href="/docs/linux/man/3-fribidi_get_bidi_type_name/">fribidi_get_bidi_type_name</a>(3), <a href="/docs/linux/man/3-fribidi_debug_status/">fribidi_debug_status</a>(3), <a href="/docs/linux/man/3-fribidi_set_debug/">fribidi_set_debug</a>(3), <a href="/docs/linux/man/3-fribidi_charset_to_unicode/">fribidi_charset_to_unicode</a>(3), <a href="/docs/linux/man/3-fribidi_unicode_to_charset/">fribidi_unicode_to_charset</a>(3), <a href="/docs/linux/man/3-fribidi_parse_charset/">fribidi_parse_charset</a>(3), <a href="/docs/linux/man/3-fribidi_mirroring_status/">fribidi_mirroring_status</a>(3), <a href="/docs/linux/man/3-fribidi_set_mirroring/">fribidi_set_mirroring</a>(3), <a href="/docs/linux/man/3-fribidi_reorder_nsm_status/">fribidi_reorder_nsm_status</a>(3), <a href="/docs/linux/man/3-fribidi_set_reorder_nsm/">fribidi_set_reorder_nsm</a>(3), <a href="/docs/linux/man/3-fribidi_log2vis_get_embedding_levels/">fribidi_log2vis_get_embedding_levels</a>(3), <a href="/docs/linux/man/3-fribidi_get_type/">fribidi_get_type</a>(3), <a href="/docs/linux/man/3-fribidi_get_par_embedding_levels/">fribidi_get_par_embedding_levels</a>(3), <a href="/docs/linux/man/3-fribidi_join_arabic/">fribidi_join_arabic</a>(3), <a href="/docs/linux/man/3-fribidi_get_joining_type/">fribidi_get_joining_type</a>(3), <a href="/docs/linux/man/3-fribidi_get_joining_types/">fribidi_get_joining_types</a>(3), <a href="/docs/linux/man/3-fribidi_get_joining_type_name/">fribidi_get_joining_type_name</a>(3), <a href="/docs/linux/man/3-fribidi_get_mirror_char/">fribidi_get_mirror_char</a>(3), <a href="/docs/linux/man/3-fribidi_shape_mirroring/">fribidi_shape_mirroring</a>(3), <a href="/docs/linux/man/3-fribidi_get_bracket/">fribidi_get_bracket</a>(3), <a href="/docs/linux/man/3-fribidi_get_bracket_types/">fribidi_get_bracket_types</a>(3), <a href="/docs/linux/man/3-fribidi_shape/">fribidi_shape</a>(3), <a href="/docs/linux/man/3-fribidi_remove_bidi_marks/">fribidi_remove_bidi_marks</a>(3), <a href="/docs/linux/man/3-fribidi_log2vis/">fribidi_log2vis</a>(3)</p>
