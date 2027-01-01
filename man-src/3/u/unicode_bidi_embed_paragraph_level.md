---
title: "unicode_bidi_embed_paragraph_level(3)"
name: "unicode_bidi_embed_paragraph_level"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_bidi_embed_paragraph_level/"
description: "unicode_bidi_embed_paragraph_level – unicode bi-directional algorithm"
---

<p>unicode_bidi, unicode_bidi_calc_levels, unicode_bidi_calc_types, unicode_bidi_calc, unicode_bidi_reorder, unicode_bidi_cleanup, unicode_bidi_cleaned_size, unicode_bidi_logical_order, unicode_bidi_combinings, unicode_bidi_needs_embed, unicode_bidi_embed, unicode_bidi_embed_paragraph_level, unicode_bidi_direction, unicode_bidi_type, unicode_bidi_setbnl, unicode_bidi_mirror, unicode_bidi_bracket_type - unicode bi-directional algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
unicode_bidi_level_t lr=UNICODE_BIDI_LR;
void unicode_bidi_calc_types(const char32_t *p, size_t n, unicode_bidi_type_t *types);
struct unicode_bidi_direction unicode_bidi_calc_levels(const char32_t *p, const unicode_bidi_type_t *types, size_t n, unicode_bidi_level_t *levels, const unicode_bidi_level_t *initial_embedding_level);
struct unicode_bidi_direction unicode_bidi_calc(const char32_t *p, size_t n, unicode_bidi_level_t *levels, const unicode_bidi_level_t *initial_embedding_level);
void unicode_bidi_reorder(char32_t *string, unicode_bidi_level_t *levels, size_t n, void (*reorder_callback)(size_t, size_t, void *), void *arg);
size_t unicode_bidi_cleanup(char32_t *string, unicode_bidi_level_t *levels, size_t n, int options, void (*removed_callback)(size_t, size_t, void *), void *arg);
size_t unicode_bidi_cleaned_size(const char32_t *string, size_t n, int options);
void unicode_bidi_logical_order(char32_t *string, unicode_bidi_level_t *levels, size_t n, unicode_bidi_level_t paragraph_embedding, void (*reorder_callback)(size_t index, size_t n, void *arg), void *arg);
void unicode_bidi_combinings(const char32_t *string, const unicode_bidi_level_t *levels, size_t n, void (*combinings)(unicode_bidi_level_t level, size_t level_start, size_t n_chars, size_t comb_start, size_t n_comb_chars, void *arg), void *arg);
int unicode_bidi_needs_embed(const char32_t *string, size_t n, const unicode_bidi_level_t *paragraph_embedding);
size_t unicode_bidi_embed(const char32_t *string, const unicode_bidi_level_t *levels, size_t n, unicode_bidi_level_t paragraph_embedding, void (*emit)(const char32_t *string, size_t n, int is_part_of_string, void *arg), void *arg);
char32_t unicode_bidi_embed_paragraph_level(const char32_t *string, size_t n, unicode_bidi_level_t paragraph_embedding);
char32_t bidi_mirror(char32_t c);
char32_t bidi_bracket_type(char32_t c, unicode_bracket_type_t *ret);
struct unicode_bidi_direction unicode_bidi_get_direction(char32_t *c, size_t n);
enum_bidi_type_t unicode_bidi_type(char32_t c);
void unicode_bidi_setbnl(char32_t *p, const unicode_bidi_type_t *types, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are related to the <b>Unicode Bi-Directional algorithm</b>[1]. They implement the algorithm up to and including step L2, and provide additional functionality of returning miscellaneous bi-directional-related metadata of Unicode characters. There's also a basic algorithm that “reverses” the bi-directional algorithm and produces a Unicode string with bi-directional markers that results in the same bi-directional string after reapplying the algorithm.</p> <h3>Calculating bi-directional rendering order</h3>
<p>The following process computes the rendering order of characters according to the Unicode Bi-Directional algorithm:</p>

<p>1.Allocate an array of unicode_bidi_type_t that's the same size as the Unicode string.</p>

<p>2.Allocate an array of unicode_bidi_level_t that's the same size as the Unicode string.</p>

<p>3.Use <b>unicode_bidi_calc_types</b>() to compute the Unicode string's characters' bi-directional types, and populate the unicode_bidi_type_t buffer.</p>

<p>4.Use <b>unicode_bidi_calc_levels</b>() to compute the Unicode string's characters' bi-directional embedding level (executes the Bi-Directional algorithm up to and including step L1). This populates the unicode_bidi_level_t buffer.</p>

<p>5.Alternatively: allocate only the unicode_bidi_level_t array and use <b>unicode_bidi_calc</b>(), which <b>malloc</b>()s the unicode_bidi_type_t buffer, calls <b>unicode_bidi_calc_levels</b>(), and then <b>free</b>()s the buffer.</p>

<p>6.Use <b>unicode_bidi_reorder</b>() to reverse any characters in the string, according to the algorithm (step L2), with an optional callback that reports which ranges of characters get reversed.</p>

<p>7.Use <b>unicode_bidi_cleanup</b>() to remove the characters from the string which are used by the bi-directional algorithm, and are not needed for rendering the text. <b>unicode_bidi_cleaned_size</b>() is available to determine, in advance, how many characters will remain.</p>
<p>The parameters to <b>unicode_bidi_calc_types</b>() are:</p>

<p>•A pointer to the Unicode string.</p>

<p>•Number of characters in the Unicode string.</p>

<p>•A pointer to an array of unicode_bidi_type_t values. The caller is responsible for allocating and deallocating this array, which has the same size as the Unicode string.</p>
<p>The parameters to <b>unicode_bidi_calc_levels</b>() are:</p>

<p>•A pointer to the Unicode string.</p>

<p>•A pointer to the buffer that was passed to <b>unicode_bidi_calc_types</b>().</p>

<p>•Number of characters in the Unicode string and the unicode_bidi_type_t buffer.</p>

<p>•A pointer to an array of unicode_bidi_level_t values. The caller is responsible for allocating and deallocating this array, which has the same size as the Unicode string.</p>

<p>•An optional pointer to a UNICODE_BIDI_LR or UNICODE_BIDI_RL value. This sets the default paragraph direction level. A null pointer computes the default paragraph direction level based on the string, as specified by the &quot;P&quot; rules of the bi-directional algorithm.</p>
<p>The parameters to <b>unicode_bidi_calc</b>() are the same except for the unicode_bidi_type_t pointer. <b>unicode_bidi_calc</b>() allocates this buffer by itself and calls <b>unicode_bidi_calc_types</b>, and destroys the buffer before returning.</p>
<p><b>unicode_bidi_calc</b>() and <b>unicode_bidi_calc_levels</b>() fill in the unicode_bidi_level_t array with the values corresponding to the embedding level of the corresponding character, according the Unicode Bidirection Algorithm (even values for left-to-right ordering, and odd values for right-to-left ordering). A value of UNICODE_BIDI_SKIP designates directional markers (from step X9).</p>
<p><b>unicode_bidi_calc</b>() and <b>unicode_bidi_calc_levels</b>() return the resolved paragraph direction level, which always matches the passed in level, if specified, else it reports the derived one. These functions return a unicode_bidi_direction structure:</p>
<table> <tr> <td colspan="3">struct unicode_bidi_direction {</td> </tr> <tr> <td> </td> <td>unicode_bidi_level_t</td> <td><i>direction</i>;</td> </tr> <tr> <td> </td> <td>int</td> <td><i>is_explicit</i>;</td> </tr> <tr> <td colspan="3">};</td> </tr>
</table>

<p><i>direction</i> gives the paragraph embedding level, UNICODE_BIDI_LR or UNICODE_BIDI_RL. <i>is_explicit</i> indicates whether: the optional pointer to a UNICODE_BIDI_LR or UNICODE_BIDI_RL value was specified (and returned in <i>direction</i>), or whether the <i>direction</i> comes from an character with an explicit direction indication.</p>
<p><b>unicode_bidi_reorder</b>() takes the actual unicode string together with the embedding values from <b>unicode_bidi_calc</b> or <b>unicode_bidi_calc_levels</b>(), then reverses the bi-directional string, as specified by step L2 of the bi-directional algorithm. The parameters to <b>unicode_bidi_reorder</b>() are:</p>

<p>•A pointer to the Unicode string.</p>

<p>•A pointer to an array of unicode_bidi_level_t values.</p>

<p>•Number of characters in the Unicode string and the unicode_bidi_level_t array.</p>

<p>•An optional <i>reorder_callback</i> function pointer.</p>
<p>A non-NULL <i>reorder_callback</i> gets invoked to report each reversed character range. The callback's first parameter is the index of the first reversed character, the second parameter is the number of reversed characters, starting at the given index of the Unicode string. The third parameter is the <i>arg</i> passthrough parameter.</p>
<p><b>unicode_bidi_reorder</b> modifies its <i>string</i> and <i>levels</i>. <i>reorder_callback</i> gets invoked after reversing each consecutive range of values in the <i>string</i> and <i>levels</i> buffers. For example: “reorder_callback(5, 7, arg)” reports that character indexes #5 through #11 got reversed.</p>
<p>A NULL <i>string</i> pointer leaves the <i>levels</i> buffer unchanged, but still invokes the <i>reorder_callback</i> as if the character string, and their embedding values, were reversed.</p>
<p>The resulting string and embedding levels are in “rendering order”, but still contain bi-directional embedding, override, boundary-neutral, isolate, and marker characters. <b>unicode_bidi_cleanup</b> removes these characters and directional markers.</p>
<p>The parameters to <b>unicode_bidi_cleanup</b>() are:</p>

<p>•The pointer to the unicode string.</p>

<p>•A non-null pointer to the directional embedding level buffer, of the same size as the string, also removes the corresponding values from the buffer, and the remaining values in the embedding level buffer get reset to levels UNICODE_BIDI_LR and UNICODE_BIDI_RL, only.</p>

<p>•The size of the unicode string and the directional embedding buffer (if not NULL).</p>

<p>•A a bitmask that selects the following options (or 0 if no options):</p><p>UNICODE_BIDI_CLEANUP_EXTRA</p>
<p>In addition to removing all embedding, override, and boundry-neutral characters as specified by step X9 of the bi-directional algorithm (the default behavior without this flag), also remove all isolation markers and implicit markers.</p>
<p>UNICODE_BIDI_CLEANUP_BNL</p>
<p>Replace all characters classified as paragraph separators with a newline character.</p>
<p>UNICODE_BIDI_CLEANUP_CANONICAL</p>
<p>A combined set of UNICODE_BIDI_CLEANUP_EXTRA and UNICODE_BIDI_CLEANUP_BNL,</p> 
<p>•A pointer to a function that gets repeatedly invoked with the index of the character that gets removed from the Unicode string.</p>

<p>•An opaque pointer that gets forwarded to the callback.</p>
<p>The function pointer (if not NULL) gets invoked to report the index of each removed character. The reported index is the index from the original string, and the callback gets invoked in strict order, from the first to the last removed character (if any).</p>
<p>The character string and the embedding level values resulting from <b>unicode_bidi_cleanup</b>() with the UNICODE_BIDI_CLEANUP_CANONICAL are in “canonical rendering order”. <b>unicode_bidi_logical_order</b>(), <b>unicode_bidi_needs_embed</b>() and <b>unicode_bidi_embed</b>() require the canonical rendering order for their string and embedding level values.</p>
<p>The parameters to <b>unicode_bidi_cleaned_size</b>() are a pointer to the unicode string, its size, and the bitmask option to <b>unicode_bidi_cleanup</b>().</p> <h3>Embedding bi-directional markers in Unicode text strings</h3>
<p><b>unicode_bidi_logical_order</b>() rearranges the string from rendering to its logical order. <b>unicode_bidi_embed</b>() adds various bi-directional markers to a Unicode string in canonical rendering order. The resulting string is not guaranteed to be identical to the original Unicode bi-directional string. The algorithm is fairly basic, but the resulting bi-directional string produces the same canonical rendering order after applying <b>unicode_bidi_calc()</b> or <b>unicode_bidi_calc_levels</b>(), <b>unicode_reorder()</b> and <b>unicode_bidi_cleanup()</b> (with the canonical option), with the same paragraph_embedding level. <b>unicode_bidi_needs_embed</b>() attempts to heuristically determine whether <b>unicode_bidi_embed</b>() is required.</p>
<p><b>unicode_bidi_logical_order</b>() gets called first, followed by <b>unicode_bidi_embed</b>() (or <b>unicode_bidi_needs_embed</b>() in order to determine whether bi-directional markers are required). Finally, <b>unicode_bidi_embed_paragraph_level</b>() optionally determines whether the resulting string's default paragraph embedding level matches the one used for the actual embedding direction, and if not returns a directional marker to be prepended to the Unicode character string, as a hint.</p>
<p><b>unicode_bidi_logical_order</b>() factors in the characters' embedding values, and the provided paragraph embedding value (UNICODE_BIDI_LR or UNICODE_BIDI_RL), and rearranges the characters and the embedding levels in left-to-right order, while simultaneously invoking the supplied reorder_callback indicating each range of characters whose relative order gets reversed. The <b>reorder_callback</b>() receives, as parameters:</p>

<p>•The starting index of the first reversed character, in the string.</p>

<p>•Number of reversed characters.</p>

<p>•Forwarded <i>arg</i> pointer value.</p>
<p>This specifies a consecutive range of characters (and directional embedding values) that get reversed (first character in the range becomes the last character, and the last character becomes the first character).</p>
<p>After <b>unicode_bidi_logical_order</b>(), <b>unicode_bidi_embed</b>() progressively invokes the passed-in callback with the contents of a bi-directional unicode string. The parameters to <b>unicode_bidi_embed</b>() are:</p>

<p>•The Unicode string.</p>

<p>•The directional embedding buffer, in canonical rendering order.</p>

<p>•The size of the string and the embedding level buffer.</p>

<p>•The paragraph embedding level, either UNICODE_BIDI_LR or UNICODE_BIDI_RL.</p>

<p>•The pointer to the callback function.</p>

<p>•An opaque pointer argument that gets forwarded to the callback function.</p>
<p>The callback receives pointers to various parts of the original string that gets passed to <b>unicode_bidi_embed</b>(), intermixed with bi-directional markers, overrides, and isolates. The callback's parameters are:</p>

<p>•The pointer to a Unicode string.</p>
<p><br/>
<b>Note</b>
<br/>
It is not a given that the callback receives pointers to progressively increasing pointers of the original string that gets passed to <b>unicode_bidi_embed</b>(). Some calls will be for individual bi-directional markers, and <b>unicode_bidi_embed</b>() also performs some additional internal reordering, on the fly, after <b>unicode_bidi_logical_order</b>()'s big hammer.</p> 
<p>•Number of characters in the Unicode string.</p>

<p>•Indication whether the Unicode string pointer is pointing to a part of the original Unicode string that's getting embedded. Otherwise this must be some marker character that's not present in the original Unicode string.</p>

<p>•Forwarded <i>arg</i> pointer value.</p>
<p>The assembled unicode string should produce the same canonical rendering order, for the same paragraph embedding level. <b>unicode_bidi_embed_paragraph_level</b>() checks if the specified Unicode string computes the given default paragraph embedding level and returns 0 if it matches. Otherwise it returns a directional marker that should be <i>prepended</i> to the Unicode string to allow <b>unicode_bidi_calc</b>'s (or <b>unicode_bidi_calc_levels</b>()) optional paragraph embedding level pointer's value to be NULL, but derive the same default embedding level. The parameters to <b>unicode_bidi_embed_paragraph_level</b>() are:</p>

<p>•The Unicode string.</p>

<p>•The size of the string.</p>

<p>•The paragraph embedding level, either UNICODE_BIDI_LR or UNICODE_BIDI_RL.</p>
<p><b>unicode_bidi_needs_embed</b>() attempts to heuristically determine whether the Unicode string, in logical order, requires bi-directional markers. The parameters to <b>unicode_bidi_embed_paragraph_level</b>() are:</p>

<p>•The Unicode string.</p>

<p>•The directional embedding buffer, in logical order.</p>

<p>•The size of the string and the embedding level buffer.</p>

<p>•A pointer to an explicit paragraph embedding level, either UNICODE_BIDI_LR or UNICODE_BIDI_RL; or a NULL pointer (see <b>unicode_bidi_calc_types</b>()'s explanation for this parameter).</p>
<p><b>unicode_bidi_needs_embed</b>() returns 0 if the Unicode string does not need explicit directional markers, or 1 if it does. This is done by using <b>unicode_bidi_calc()</b>, <b>unicode_bidi_reorder()</b>, <b>unicode_bidi_logical_order</b> and then checking if the end result is different from what was passed in.</p> <h3>Combining character ranges</h3>
<p><b>unicode_bidi_combinings</b>() reports consecutive sequences of one or more combining marks in bidirectional text (which can be either in rendering or logical order) that have the same embedding level. It takes the following parameters:</p>

<p>•The Unicode string.</p>

<p>•The directional embedding buffer, in logical or rendering order. A NULL value for this pointer is equivalent to a directional embedding buffer with a level of 0 for every character in the Unicode string.</p>

<p>•Number of characters in the Unicode string.</p>

<p>•The pointer to the callback function.</p>

<p>•An opaque pointer argument that gets forwarded to the callback function.</p>
<p>The callback function gets invoked for every consecutive sequence of one or more characters that have a canonical combining class other than 0, and with the same embedding level. The parameters to the callback function are:</p>

<p>•The embedding level of the combining characters.</p>

<p>•The starting index of a consecutive sequence of all characters with the same embedding level.</p>

<p>•The number of characters with the same embedding level.</p>

<p>•The starting index of a consecutive sequence of all characters with the same embedding level and a canonical combining class other than 0. This will always be equal to or greater than the value of the second parameter.</p>

<p>•The number of consecutive characters with the characters with the same embedding level and a canonical combining class other than 0. The last character included in this sequence will always be less than or equal to the last character in the sequence defined by the second and the third parameters.</p>

<p>•The opaque pointer argument that was passed to <b>unicode_bidi_combinings</b>.</p>
<p>A consecutive sequence of Unicode characters with non-0 combining classes but different embedding levels gets reported individually, for each consecutive sequence with the same embedding level.</p>
<p>This function helps with reordering the combining characters in right-to-left-rendered text. Right-to-left text reversed by <b>unicode_bidi_reorder</b>() results in combining characters preceding their starter character. They get reversed no differently than any other character. The same thing also occurs after <b>unicode_bidi_logical_order</b>() reverses everything back. Use <b>unicode_bidi_combinings</b> to identify consecutive sequences of combining characters followed by their original starter.</p>
<p>The callback may reorder the characters identified by its third and the fourth parameters in the manner described below. <b>unicode_bidi_reorder</b>'s parameter is pointers to a constant Unicode string; but it can modify the string (via an out-of-band mutable pointer) subject to the following conditions:</p>

<p>•The characters identified by the third and the fourth parameter may be modified.</p>

<p>•If the last character in this sequence is not the last character included in the range specified by the first and the second character, then one more character after the last character may also be modified.</p><p>This is, presumably, the original starter that preceded the combining characters before the entire sequence was reversed.</p> <p>Here's an example of a callback that reverses combining characters and their immediately-following starter character:</p>
 <pre>void reorder_right_to_left_combining(unicode_bidi_level_t level,
                                     size_t level_start,
                                     size_t n_chars,
                                     size_t comb_start,
                                     size_t n_comb_chars,
                                     void *arg)
{
    /* Let's say that this is the Unicode string */
    char32_t *buf=(char32_t *)arg;
    if ((level &amp; 1) == 0)
        return; /* Left-to-right text not reversed */
    char32_t *b=buf+comb_start;
    char32_t *e=b+n_comb_chars;
    /*
    ** Include the starter characters in the reversed range.
    ** The semantics of the combining characters with different
    ** embedding levels -- so they get reported here separately -- is
    ** not specified. This will reverse just the combining marks, and
    ** they're on their own.
    */
    if (comb_start + n_comb_chars &lt; level_start + n_chars)
        ++e;
    while (b &lt; e)
    {
        char32_t t;
        --e;
        t=*b;
        *b=*e;
        *e=t;
        ++b;
    }
}</pre> <h3>Miscellaneous utility functions</h3>
<p><b>unicode_bidi_get_direction</b> takes a pointer to a unicode string, the number of characters in the unicode string, and determines default paragraph level level. <b>unicode_bidi_get_direction</b> returns a struct with the following fields:</p>
<p><i>direction</i></p>
<p>This value is either UNICODE_BIDI_LR or UNICODE_BIDI_RL (left to right or right to left).</p>
<p><i>is_explicit</i></p>
<p>This value is a flag. A non-0 value indicates that the embedding level was derived from an explicit character type (L, R or AL) from the stirng. A 0 value indicates the default paragraph direction, no explicit character was found in the string.</p>
<p><b>unicode_bidi_type</b> looks up each character's bi-directional character type.</p>
<p><b>unicode_bidi_setbnl</b> takes a pointer to a unicode string, a pointer to an array of enum_bidi_type_t values and the number of characters in the string and the array. <b>unicode_bidi_setbnl</b> replaces all paragraph separators in the unicode string with a newline character (same as the UNICODE_BIDI_CLEANUP_BNL option to <b>unicode_bidi_cleanup</b>.</p>
<p><b>unicode_bidi_mirror</b> returns the glyph that's a mirror image of the parameter (i.e. an open parenthesis for a close parenthesis, and vice versa); or the same value if there is no mirror image (this is the Bidi_Mirrored=Yes property).</p>
<p><b>unicode_bidi_bracket_type</b> looks up each bracket character and returns its opposite, or the same value if the character is not a bracket that has an opposing bracket character (this is the Bidi_Paired_Bracket_type property). A non-NULL <i>ret</i> gets initialized to either UNICODE_BIDI_o, UNICODE_BIDI_c or UNICODE_BIDI_n.</p> <h2>SEE ALSO</h2>
<p><b>TR-9</b>[1], <b>unicode::bidi</b>(3), <b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7),</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Unicode Bi-Directional algorithm</dd>
</dl>
<p>https://www.unicode.org/reports/tr9/tr9-51.html</p>
