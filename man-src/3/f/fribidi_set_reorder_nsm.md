---

title: "fribidi_set_reorder_nsm(3)"
name: "fribidi_set_reorder_nsm"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fribidi_set_reorder_nsm/"
description: "fribidi_set_reorder_nsm – set marks reordering on or off"
---

<p>fribidi_set_reorder_nsm – set marks reordering on or off</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fribidi.h&gt;
fribidi_boolean fribidi_set_reorder_nsm(fribidi_boolean state);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>fribidi_boolean state</b></dt> 
<dd>New state to set.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is used to turn non-spacing marks reordering on or off. Reordering non-spacing marks is the act of placing non-spacing marks (bidi class NSM) after their base character in a right-to-left resolved context. If your rendering engine expects non-spacing marks always after the base character in the memory representation of the visual string, you need this option on. An example of where people may need it off is when rendering in the console when non-spacing marks cannot be applied on top of the base character.</p>
<p>This flag is on by default. This function is deprecated and only used with other deprecated functions.</p> <h2>RETURNS</h2>
<p>The new marks reordering status.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-fribidi_shape_arabic/">fribidi_shape_arabic</a>(3), <a href="/docs/linux/man/3-fribidi_get_par_direction/">fribidi_get_par_direction</a>(3), <a href="/docs/linux/man/3-fribidi_get_par_embedding_levels_ex/">fribidi_get_par_embedding_levels_ex</a>(3), <a href="/docs/linux/man/3-fribidi_reorder_line/">fribidi_reorder_line</a>(3), <a href="/docs/linux/man/3-fribidi_get_bidi_type/">fribidi_get_bidi_type</a>(3), <a href="/docs/linux/man/3-fribidi_get_bidi_types/">fribidi_get_bidi_types</a>(3), <a href="/docs/linux/man/3-fribidi_get_bidi_type_name/">fribidi_get_bidi_type_name</a>(3), <a href="/docs/linux/man/3-fribidi_debug_status/">fribidi_debug_status</a>(3), <a href="/docs/linux/man/3-fribidi_set_debug/">fribidi_set_debug</a>(3), <a href="/docs/linux/man/3-fribidi_charset_to_unicode/">fribidi_charset_to_unicode</a>(3), <a href="/docs/linux/man/3-fribidi_unicode_to_charset/">fribidi_unicode_to_charset</a>(3), <a href="/docs/linux/man/3-fribidi_parse_charset/">fribidi_parse_charset</a>(3), <a href="/docs/linux/man/3-fribidi_mirroring_status/">fribidi_mirroring_status</a>(3), <a href="/docs/linux/man/3-fribidi_set_mirroring/">fribidi_set_mirroring</a>(3), <a href="/docs/linux/man/3-fribidi_reorder_nsm_status/">fribidi_reorder_nsm_status</a>(3), <a href="/docs/linux/man/3-fribidi_log2vis_get_embedding_levels/">fribidi_log2vis_get_embedding_levels</a>(3), <a href="/docs/linux/man/3-fribidi_get_type/">fribidi_get_type</a>(3), <a href="/docs/linux/man/3-fribidi_get_type_internal/">fribidi_get_type_internal</a>(3), <a href="/docs/linux/man/3-fribidi_get_par_embedding_levels/">fribidi_get_par_embedding_levels</a>(3), <a href="/docs/linux/man/3-fribidi_join_arabic/">fribidi_join_arabic</a>(3), <a href="/docs/linux/man/3-fribidi_get_joining_type/">fribidi_get_joining_type</a>(3), <a href="/docs/linux/man/3-fribidi_get_joining_types/">fribidi_get_joining_types</a>(3), <a href="/docs/linux/man/3-fribidi_get_joining_type_name/">fribidi_get_joining_type_name</a>(3), <a href="/docs/linux/man/3-fribidi_get_mirror_char/">fribidi_get_mirror_char</a>(3), <a href="/docs/linux/man/3-fribidi_shape_mirroring/">fribidi_shape_mirroring</a>(3), <a href="/docs/linux/man/3-fribidi_get_bracket/">fribidi_get_bracket</a>(3), <a href="/docs/linux/man/3-fribidi_get_bracket_types/">fribidi_get_bracket_types</a>(3), <a href="/docs/linux/man/3-fribidi_shape/">fribidi_shape</a>(3), <a href="/docs/linux/man/3-fribidi_remove_bidi_marks/">fribidi_remove_bidi_marks</a>(3), <a href="/docs/linux/man/3-fribidi_log2vis/">fribidi_log2vis</a>(3)</p>
