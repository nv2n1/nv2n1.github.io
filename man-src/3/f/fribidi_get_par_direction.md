---

title: "fribidi_get_par_direction(3)"
name: "fribidi_get_par_direction"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fribidi_get_par_direction/"
description: "fribidi_get_par_direction – get base paragraph direction"
---

<p>fribidi_get_par_direction – get base paragraph direction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fribidi.h&gt;
FriBidiParType fribidi_get_par_direction
(
const FriBidiCharType *bidi_types,
const FriBidiStrIndex len
);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>const FriBidiCharType *bidi_types</b></dt> 
<dd>Input list of bidi types as returned by fribidi_get_bidi_types(). <p>Since there are 23 possible values for a <b>const FriBidiCharType</b>, they are not all listed here.</p> </dd> 
<dt><b>const FriBidiStrIndex len</b></dt> 
<dd>Input string length.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function finds the base direction of a single paragraph, as defined by rule P2 of the Unicode Bidirectional Algorithm available at http://www.unicode.org/reports/tr9/#P2.</p>
<p>You typically do not need this function as fribidi_get_par_embedding_levels() knows how to compute base direction itself, but you may need this to implement a more sophisticated paragraph direction handling. Note that you can pass more than a paragraph to this function and the direction of the first non-neutral paragraph is returned, which is a very good heuristic to set direction of the neutral paragraphs at the beginning of text. For other neutral paragraphs, you better use the direction of the previous paragraph.</p> <h2>RETURNS</h2>
<p>Base pargraph direction. No weak paragraph direction is returned, only LTR, RTL, or ON.</p>
<p>Possible values for a <b>FriBidiParType</b> are as follows:</p> <dl> 
<dt><b>FRIBIDI_PAR_LTR</b></dt> 
<dd>Left-To-Right paragraph.</dd> 
<dt><b>FRIBIDI_PAR_RTL</b></dt> 
<dd>Right-To-Left paragraph.</dd> 
<dt><b>FRIBIDI_PAR_ON</b></dt> 
<dd>DirectiOn-Neutral paragraph.</dd> 
<dt><b>FRIBIDI_PAR_WLTR</b></dt> 
<dd>Weak Left To Right paragraph.</dd> 
<dt><b>FRIBIDI_PAR_WRTL</b></dt> 
<dd>Weak Right To Left paragraph.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-fribidi_shape_arabic/">fribidi_shape_arabic</a>(3), <a href="/docs/linux/man/3-fribidi_get_par_embedding_levels_ex/">fribidi_get_par_embedding_levels_ex</a>(3), <a href="/docs/linux/man/3-fribidi_reorder_line/">fribidi_reorder_line</a>(3), <a href="/docs/linux/man/3-fribidi_get_bidi_type/">fribidi_get_bidi_type</a>(3), <a href="/docs/linux/man/3-fribidi_get_bidi_types/">fribidi_get_bidi_types</a>(3), <a href="/docs/linux/man/3-fribidi_get_bidi_type_name/">fribidi_get_bidi_type_name</a>(3), <a href="/docs/linux/man/3-fribidi_debug_status/">fribidi_debug_status</a>(3), <a href="/docs/linux/man/3-fribidi_set_debug/">fribidi_set_debug</a>(3), <a href="/docs/linux/man/3-fribidi_charset_to_unicode/">fribidi_charset_to_unicode</a>(3), <a href="/docs/linux/man/3-fribidi_unicode_to_charset/">fribidi_unicode_to_charset</a>(3), <a href="/docs/linux/man/3-fribidi_parse_charset/">fribidi_parse_charset</a>(3), <a href="/docs/linux/man/3-fribidi_mirroring_status/">fribidi_mirroring_status</a>(3), <a href="/docs/linux/man/3-fribidi_set_mirroring/">fribidi_set_mirroring</a>(3), <a href="/docs/linux/man/3-fribidi_reorder_nsm_status/">fribidi_reorder_nsm_status</a>(3), <a href="/docs/linux/man/3-fribidi_set_reorder_nsm/">fribidi_set_reorder_nsm</a>(3), <a href="/docs/linux/man/3-fribidi_log2vis_get_embedding_levels/">fribidi_log2vis_get_embedding_levels</a>(3), <a href="/docs/linux/man/3-fribidi_get_type/">fribidi_get_type</a>(3), <a href="/docs/linux/man/3-fribidi_get_type_internal/">fribidi_get_type_internal</a>(3), <a href="/docs/linux/man/3-fribidi_get_par_embedding_levels/">fribidi_get_par_embedding_levels</a>(3), <a href="/docs/linux/man/3-fribidi_join_arabic/">fribidi_join_arabic</a>(3), <a href="/docs/linux/man/3-fribidi_get_joining_type/">fribidi_get_joining_type</a>(3), <a href="/docs/linux/man/3-fribidi_get_joining_types/">fribidi_get_joining_types</a>(3), <a href="/docs/linux/man/3-fribidi_get_joining_type_name/">fribidi_get_joining_type_name</a>(3), <a href="/docs/linux/man/3-fribidi_get_mirror_char/">fribidi_get_mirror_char</a>(3), <a href="/docs/linux/man/3-fribidi_shape_mirroring/">fribidi_shape_mirroring</a>(3), <a href="/docs/linux/man/3-fribidi_get_bracket/">fribidi_get_bracket</a>(3), <a href="/docs/linux/man/3-fribidi_get_bracket_types/">fribidi_get_bracket_types</a>(3), <a href="/docs/linux/man/3-fribidi_shape/">fribidi_shape</a>(3), <a href="/docs/linux/man/3-fribidi_remove_bidi_marks/">fribidi_remove_bidi_marks</a>(3), <a href="/docs/linux/man/3-fribidi_log2vis/">fribidi_log2vis</a>(3)</p>
