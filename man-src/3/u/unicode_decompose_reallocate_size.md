---
title: "unicode_decompose_reallocate_size(3)"
name: "unicode_decompose_reallocate_size"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_decompose_reallocate_size/"
description: "unicode_decompose_reallocate_size – unicode canonical normalization and denormalization"
---

<p>unicode_canonical, unicode_ccc, unicode_decomposition_init, unicode_decomposition_deinit, unicode_decompose, unicode_decompose_reallocate_size, unicode_compose, unicode_composition_init, unicode_composition_deinit, unicode_composition_apply - unicode canonical normalization and denormalization</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
unicode_canonical_t unicode_canonical(char32_t c);
uint8_t unicode_ccc(char32_t c);
void unicode_decomposition_init(unicode_decomposition_t *info, char32_t *string, size_t *string_size, void *arg);
int unicode_decompose(unicode_decomposition_t *info);
void unicode_decomposition_deinit(unicode_decomposition_t *info);
size_t unicode_decompose_reallocate_size(unicode_decomposition_t *info, const size_t *sizes, size_t n);
int unicode_compose(char32_t *string, size_t string_size, int flags, size_t *new_size);
int unicode_composition_init(const char32_t *string, size_t string_size, int flags, unicode_composition_t *compositions);
void unicode_composition_deinit(unicode_composition_t *compositions);
size_t unicode_composition_apply(char32_t *string, size_t string_size, unicode_composition_t *compositions);</code></pre><h2>DESCRIPTION</h2>
<p>These functions compose or decompose a Unicode string into a canonical or a compatible normalized form.</p>
<p><b>unicode_canonical</b>() looks up the character's <b>canonical and compatibility mapping</b>[1]. <b>unicode_canonical</b>() returns a structure with the following fields:</p>
<p><i>canonical_chars</i></p>
<p>A pointer to the canonical or equivalent representation of the character.</p>
<p><i>n_canonical_chars</i></p>
<p>Number of characters in the <i>canonical_chars</i>.</p>
<p><i>format</i></p>
<p>A value of UNICODE_CANONICAL_FMT_NONE indicates a canonical mapping, other values indicate a compatibility equivalent mapping.</p>
<p>A NULL <i>canonical_chars</i> (with a 0 <i>n_canonical_chars</i>) indicates that the character has no canonical or compatibility equivalence.</p>
<p><b>unicode_ccc</b>() returns the character's canonical combining class value.</p>
<p><b>unicode_decomposition_init</b>(), <b>unicode_decompose</b>() and <b>unicode_decomposition_deinit</b>() implement a complete interface for decomposing a Unicode string:</p>
 <pre>unicode_decomposition_t info;
unicode_decomposition_init(&amp;info, before, (size_t)-1, NULL);
info.decompose_flags=UNICODE_DECOMPOSE_FLAG_QC;
unicode_decompose(&amp;info);
unicode_decomposition_deinit(&amp;info);</pre> <p><b>unicode_decomposition_init</b>() initializes a new unicode_decomposition_t structure, that gets passed in as its first parameter. The second parameter is a pointer to a Unicode string, with the number of characters in the string in the third parameter. A string size of -1 indicates a \0-terminated string and calculates its <i>string_size</i> (which does not include the trailing \0. The last parameter is a void *, an opaque pointer that gets stored in the initialized unicode_decomposition_t object:</p>
<table> <tr> <td colspan="5">typedef struct unicode_decomposition {</td> </tr> <tr> <td> </td> <td>char32_t</td> <td colspan="3">*<i>string</i>;</td> </tr> <tr> <td> </td> <td>size_t</td> <td colspan="3"><i>string_size</i>;</td> </tr> <tr> <td> </td> <td>int</td> <td colspan="3"><i>decompose_flags</i>;</td> </tr> <tr> <td> </td> <td>int</td> <td colspan="3">(*<i>reallocate)(</i></td> </tr> <tr> <td> </td> <td> </td> <td> </td> <td>struct unicode_decomposition</td> <td>*<i>info</i>,</td> </tr> <tr> <td> </td> <td> </td> <td> </td> <td>const size_t</td> <td>*<i>offsets</i>,</td> </tr> <tr> <td> </td> <td> </td> <td> </td> <td>const size_t</td> <td>*<i>sizes</i>,</td> </tr> <tr> <td> </td> <td> </td> <td> </td> <td>size_t</td> <td><i>n</i></td> </tr> <tr> <td> </td> <td> </td> <td style="text-align: right;">);</td> </tr> <tr> <td> </td> <td>void</td> <td colspan="3">*<i>arg</i>;</td> </tr> <tr> <td colspan="5">} unicode_decomposition_t;</td> </tr>
</table>

<p><b>unicode_decompose</b>() proceeds and decomposes the <i>string</i> and replaces it with its decomposed <i>string</i> version.</p>
<p>unicode_decomposition_t's <i>string</i>, <i>string_size</i> and <i>arg</i> are copies of <b>unicode_decomposition_init</b>'s parameters. <b>unicode_decomposition_init</b> initializes all other fields to their default values.</p>
<p>The <i>decompose_flags</i> bitmask gets initialized to 0, and is a bit mask:</p>
<p>UNICODE_DECOMPOSE_FLAG_QC</p>
<p>Check each character's appropriate “quick check” property and skip decomposing Unicode characters that would get re-composed by <b>unicode_composition_apply</b>().</p>
<p>UNICODE_DECOMPOSE_FLAG_COMPAT</p>
<p>Perform a compatibility decomposition instead of a canonical decomposition.</p>
<p><i>reallocate</i> is a pointer to a function that gets called to reallocate a larger <i>string</i>. <b>unicode_decompose</b>() determines which characters in the <i>string</i> need decomposing and calls the <i>reallocate</i> function pointer zero or more times. Each call to <i>reallocate</i> passes information about where new characters will get inserted into the <i>string</i>.</p>
<p><i>reallocate</i> only needs to grow the size of the buffer where <i>string</i> points so that it's big enough to hold a larger, decomposed string; then update <i>string</i> accordingly. <i>reallocate</i> should not update <i>string_size</i> or make any changes to the existing <i>string</i>, that's <b>unicode_decompose</b>()'s job (after <i>reallocate</i> returns).</p>
<p>The <i>reallocate</i> callback function receives the following parameters.</p>

<p>•A pointer to the unicode_decomposition_t and, notably, its <i>arg</i>.</p>

<p>•A pointer to the array of offset indexes in the <i>string</i> where new characters will get inserted in order to hold the decomposed string.</p>

<p>•A pointer to the array that holds the number of characters that get inserted each corresponding offset.</p>

<p>•The size of the two arrays.</p>
<p><i>reallocate</i> must update the <i>string</i> if necessary to hold at least the number of characters that's the sum total of the initial <i>string_size</i> and the sum total of al <i>sizes</i>.</p>
<p><b>unicode_decomposition_init</b>() initializes the <i>reallocate</i> pointer to a default implementation that uses <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3) and updates <i>string</i> with its return value. The application can use its own <i>reallocate</i> to handle this task on its own, and use <b>unicode_decompose_reallocate_size</b> to compute the minimum string size:</p>
 <pre>size_t unicode_decompose_reallocate_size(unicode_decomposition_t *info,
                                         const size_t *sizes,
                                         size_t n)
{
    size_t i;
    size_t new_size=info-&gt;string_size;
    for (i=0; i&lt;n; ++i)
        new_size += sizes[i];
    return new_size;
}
	      </pre> <p>The <i>reallocate</i> function returns 0 on success and a non-0 error code to report a failure; and <i>unicode_decompose</i>() does the same. The only error condition from <i>unicode_decompose</i>() is a non-0 error code from the <i>reallocate</i> function. Otherwise: a successful decomposition results in <i>unicode_decompose</i>() returning 0 and <b>unicode_decomposition_init</b>()'s <i>string</i> pointing to the decomposed string and <i>string_size</i> giving the number of characters in the decomposed string.</p>

<p><br/>
<b>Note</b>
</p><p><i>string_size</i> does not include the trailing \0 character. The input string also has its <i>string_size</i> specified without counting its \0 character. The default implementation of <i>reallocate</i> allocates an extra char32_t ands sets it to a \0. Therefore:</p>

<p>•If the Unicode string before decomposition has a trailing \0 and no decomposition occurs, and no calls to <i>reallocate</i> takes place: the <i>string</i> in the unicode_decomposition_t is unchanged and it's still \0-terminated.</p>

<p>•The default <i>reallocate</i> allocates an extra char32_t ands sets it to a \0; and it takes care of that for the decomposed string.</p>

<p>•An application that provides its own replacement <i>reallocate</i> is responsible for doing the same, if it wants the decomposed string to be \0 terminated.</p>
 
<p><br/>
<b>Note</b>
</p><p>Multiple calls to the <i>reallocate</i> callback are possible. Each call to <i>reallocate</i> reflect the prior calls' decompositions. Example: the original string has five characters and the first call to <i>reallocate</i> had two offsets, at position 1 and 3, with a value of 1 for their both <i>sizes</i>. This effects transforming an original Unicode string &quot;AAAAA&quot; into &quot;AXAAXAA&quot; (with “A” representing unspecified characters in the original string, and “X” showing the two characters added in the first call to <b>reallocate</b>.</p>
<p>A second call to <i>varname</i> with am offset at position 4, and a size of 1, results in the updated string of &quot;AXAAYXAA&quot; (with “Y”) marking an unspecified character inserted by the second call.</p>
 
<p><br/>
<b>Note</b>
</p><p>Unicode string decomposition involves replacing a given Unicode character with one or more other characters. The sizes given to <i>reallocate</i> reflect the net addition to the Unicode string. For example: decomposing one Unicode character into three decomposed characters results in a call to <i>reallocate</i> reporting an insert of two more characters.</p>
 
<p><br/>
<b>Note</b>
</p><p><i>offsets</i> actually report the indices of each Unicode character that's getting decomposed. A 1:1 decomposition of a Unicode Character gets reported as an additional <i>sizes</i> entry of 0.</p>
 <p><b>unicode_decomposition_deinit</b>() releases all resources and destroys the unicode_decomposition_t; it is no longer valid.</p>

<p><br/>
<b>Note</b>
</p><p><b>unicode_decomposition_deinit</b>() does not <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the <i>string</i>. The original string gets passed in to <b>unicode_decomposition_init</b>() and the decomposed string is left in the <i>string</i>.</p>
 <p>The default implementation of the <i>reallocate</i> function assumes the <i>string</i> is a <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)-ed string, and <b>realloc</b>s it.</p>

<p><br/>
<b>Note</b>
</p><p>At this time <b>unicode_decomposition_deinit</b>() does nothing. All code should explicitly call it in order to remain forward-compatible (at the source level).</p>
 <p><b>unicode_compose</b>() performs a canonical composition of a decomposed string. Its parameters are:</p>

<p>•A pointer to the decomposed Unicode string.</p>

<p>•The number of characters in the Unicode string. The Unicode string does not need to be \0-terminated; if it is this number does not include it.</p>

<p>•A flags bitmask, which can have the following values:</p><p>UNICODE_COMPOSE_FLAG_REMOVEUNUSED</p>
<p>Remove all combining marks after doing all canonical compositions. Normally any unused combining marks are left in place, in the combined text. This option removes them.</p>
<p>UNICODE_COMPOSE_FLAG_ONESHOT</p>
<p>Perform canonical composition once per character, and do not attempt to combine any resulting combined characters again.</p> 
<p>•A non-NULL pointer to a size_t.</p><p>A successful composition sets this size_t to the number of characters in the combined string, and returns 0. The combined string gets placed back into the <i>string</i> parameter, this string gets combined in place and this gives the size of the combined string.</p>
<p><b>unicode_compose</b>() returns a non-zero value to indicate an error.</p> <p><b>unicode_composition_init</b>(), <b>unicode_composition_apply</b>() and <b>unicode_composition_deinit</b>() implement a detailed interface for canonical composition of a decomposed Unicode string:</p>
 <pre>unicode_compositions_t compositions;
if (unicode_composition_init(str, strsize, flags, &amp;compositions) == 0)
{
    size_t new_size=unicode_composition_apply(str, strsize, &amp;compositions);
    unicode_composition_deinit(&amp;compositions);
}</pre> <p>The first two parameters to both <b>unicode_composition_init</b>() and <b>unicode_composition_apply</b>() are the same: the Unicode string and the number of characters (not including any trailing \0 character) in the Unicode string.</p>
<p><b>unicode_composition_init</b>()'s additional parameters are: any optional flags (see <b>unicode_compose()</b> for a list of available flags), and the address of a unicode_composition_t object. A non-0 return from <b>unicode_composition_init</b>() indicates an error. <b>unicode_composition_init</b>() indicates success by returning 0 and initializing the unicode_composition_t's object which contains a pointer to an array of pointers to of unicode_compose_info objects, and the number of pointers. <b>unicode_composition_init</b>() does not change the string; the only thing it does is initialize the unicode_composition_t object.</p>
<p><b>unicode_composition_apply</b>() applies the compositions to the <i>string</i>, in place, and returns the new size of the <i>string</i> (also not including the \0 byte, however it does append one if the composed string is smaller, so the composed string is \0-terminated if the decomposed string was).</p>
<p>It is necessary to call <b>unicode_composition_deinit</b>() to free all memory that was allocated for the unicode_composition_t object:</p>
<table> <tr> <td colspan="3">struct unicode_compose_info {</td> </tr> <tr> <td> </td> <td>size_t</td> <td><i>index</i>;</td> </tr> <tr> <td> </td> <td>size_t</td> <td><i>n_composed</i>;</td> </tr> <tr> <td> </td> <td>char32_t</td> <td>*<i>composition</i>;</td> </tr> <tr> <td> </td> <td>size_t</td> <td><i>n_composition</i>;</td> </tr> <tr> <td colspan="3">};</td> </tr> <tr> <td colspan="3"> </td> </tr> <tr> <td colspan="3">typedef struct {</td> </tr> <tr> <td> </td> <td>struct unicode_compose_info</td> <td>**<i>compositions</i>;</td> </tr> <tr> <td> </td> <td>size_t</td> <td><i>n_compositions</i>;</td> </tr> <tr> <td colspan="3">} unicode_composition_t;</td> </tr>
</table>

<p><i>index</i> gives the character index in the <i>string</i> where each composition occurs. <i>n_composed</i> gives the number of characters in the original string that get composed. The composed characters are the <i>composition</i>; and <i>n_composition</i> gives the number of composed characters.</p>
<p>Effectively: at the <i>index</i> position in the original string, #<i>n_composed</i> characters get removed and there are #<i>n_composition</i> characters that replace them (always <i>n_composed</i> or less).</p>

<p><br/>
<b>Note</b>
</p><p>The UNICODE_COMPOSE_FLAG_REMOVEUNUSED flag has the effect of including the combining marks that did not get combined in the <i>n_composed</i> count. It's possible that, in this case, <i>n_composition</i> is 0. This indicates complete removal of the combining marks, without anything getting combined in their place.</p>
 <p><b>unicode_composition_init</b>() sets unicode_composition_t's <i>compositions</i> pointer to an array of pointers to unicode_compose_infos that are sorted according to their <i>index</i>. <i>n_compositions</i> gives the number of pointers in the array, and is 0 if there are no compositions, the array is empty. The empty array gets interpreted accordingly when it gets passed to <b>unicode_composition_apply</b>() and <b>unicode_composition_deinit</b>(): nothing happens. <b>unicode_composition_apply</b>() simply returns the size of the unchanged <i>string</i>, and <b>unicode_composition_deinit</b>() does a pro-forma cleanup.</p> <h2>SEE ALSO</h2>
<p><b>TR-15</b>[2], <b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b>unicode::canonical</b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>canonical and compatibility mapping</dd>
</dl>
<p>https://www.unicode.org/reports/tr15/tr15-57.html</p>
<dl> 
<dt> 2.</dt> 
<dd>TR-15</dd>
</dl>
<p>https://www.unicode.org/reports/tr15/tr15-57.html</p>
