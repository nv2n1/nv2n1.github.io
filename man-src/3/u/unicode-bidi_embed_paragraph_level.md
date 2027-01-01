---
title: "unicode::bidi_embed_paragraph_level(3)"
name: "unicode-bidi_embed_paragraph_level"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-bidi_embed_paragraph_level/"
description: "unicode::bidi_embed_paragraph_level – unicode bi-directional algorithm"
---

<p>unicode::bidi, unicode::bidi_calc, unicode::bidi_calc_types, unicode::bidi_reorder, unicode::bidi_cleanup, unicode::bidi_logical_order, unicode::bidi_combinings, unicode::bidi_needs_embed, unicode::bidi_embed, unicode::bidi_embed_paragraph_level, unicode::bidi_get_direction, unicode::bidi_override - unicode bi-directional algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
struct unicode::bidi_calc_types {
  bidi_calc_types(const std::u32string &amp; string);
  std::vector&lt;unicode_bidi_type_t&gt; types ;
  void setbnl(std::u32string &amp; string);
}.fi
std::tuple&lt;std::vector&lt;unicode_bidi_level_t&gt;, struct unicode_bidi_direction&gt; unicode::bidi_calc(const unicode::bidi_calc_types &amp;ustring);
std::tuple&lt;std::vector&lt;unicode_bidi_level_t&gt;, struct unicode_bidi_direction&gt; unicode::bidi_calc(const unicode::bidi_calc_types &amp;ustring, unicode_bidi_level_t embedding_level);
int unicode::bidi_reorder(std::u32string &amp;string, std::vector&lt;unicode_bidi_level_t&gt; &amp;embedding_level, const std::function&lt;void (size_t, size_t)&gt; &amp;reorder_callback=[](size_t, size_t){}, size_t starting_pos=0, size_t n=(size_t)-1);
void unicode::bidi_reorder(std::vector&lt;unicode_bidi_level_t&gt; &amp;embedding_level, const std::function&lt;void (size_t, size_t)&gt; &amp;reorder_callback=[](size_t, size_t){}, size_t starting_pos=0, size_t n=(size_t)-1);
void unicode::bidi_cleanup(std::u32string &amp;string, const std::function&lt;void (size_t)&gt; &amp;removed_callback=[](size_t){}, int cleanup_options);
int unicode::bidi_cleanup(std::u32string &amp;string, std::vector &lt;unicode_bidi_level_t&gt; &amp;levels, const std::function&lt;void (size_t)&gt; &amp;removed_callback=[](size_t){}, int cleanup_options=0);
int unicode::bidi_cleanup(std::u32string &amp;string, std::vector &lt;unicode_bidi_level_t&gt; &amp;levels, const std::function&lt;void (size_t)&gt; &amp;removed_callback, int cleanup_options, size_t starting_pos, size_t n);
int unicode::bidi_logical_order(std::u32string &amp;string, std::vector &lt;unicode_bidi_level_t&gt; &amp;levels, unicode_bidi_level_t paragraph_embedding, const std::function&lt;void (size_t, size_t)&gt; &amp;reorder_callback=[](size_t, size_t){}, size_t starting_pos=0, size_t n=(size_t)-1);
void unicode::bidi_combinings(const std::u32string_view &amp;string, const std::vector &lt;unicode_bidi_level_t&gt; &amp;levels, const std::function &lt;void (unicode_bidi_level_t level, size_t level_start, size_t n_chars, size_t comb_start, size_t n_comb_chars)&gt; &amp;callback);
void unicode::bidi_combinings(const std::u32string_view &amp;string, const std::function &lt;void (unicode_bidi_level_t level, size_t level_start, size_t n_chars, size_t comb_start, size_t n_comb_chars)&gt; &amp;callback);
void unicode::bidi_logical_order(std::vector &lt;unicode_bidi_level_t&gt; &amp;levels, unicode_bidi_level_t paragraph_embedding, const std::function&lt;void (size_t, size_t)&gt; &amp;reorder_callback, size_t starting_pos=0, size_t n=(size_t)-1);
bool unicode::bidi_needs_embed(const std::u32string_view &amp;string, const std::vector &lt;unicode_bidi_level_t&gt; &amp;levels, const unicode_bidi_level_t (paragraph_embedding=NULL, size_t starting_pos=0, size_t n=(size_t)-1);
int unicode::bidi_embed(const std::u32string_new &amp;string, const std::vector &lt;unicode_bidi_level_t&gt; &amp;levels, unicode_bidi_level_t paragraph_embedding, const std::function&lt;void (const char32_t *, size_t, bool)&gt; &amp;callback);
std::u32string unicode::bidi_embed(const std::u32string &amp;string, const std::vector &lt;unicode_bidi_level_t&gt; &amp;levels, unicode_bidi_level_t paragraph_embedding);
char32_t unicode::bidi_embed_paragraph_level(const std::u32string_view &amp;string, unicode_bidi_level_t paragraph_embedding);
unicode_bidi_direction bidi_get_direction(const std::u32string_view &amp;string, size_t starting_pos=0, size_t n=(size_t)-1);
std::u32string bidi_override(const std::u32string_view &amp;string, unicode_bidi_level_t direction, int cleanup_options=0);</code></pre><h2>DESCRIPTION</h2>
<p>These functions implement the C++ interface for the <b>Unicode Bi-Directional algorithm</b>[1]. See the description of the underlying <b>unicode_bidi</b>(3) C library API for more information. C++ specific notes:</p>

<p>•<b>unicode::bidi_calc</b> returns the directional embedding value buffer and the calculated paragraph embedding level. Its <i>ustring</i> is implicitly converted from a std::u32string:</p> <pre>std::u32string text;
auto [levels, direction]=unicode::bidi_calc(text);
</pre>
<p>Alternatively a unicode::bidi_calc_types objects gets constructed from the same std::u32string and then passed directly to <b>unicode::bidi_calc</b>:</p> <pre>std::u32string text;
unicode::bidi_calc_types types{text};
types.setbnl(text); // Optional
// types.types is a std::vector of enum_bidi_types_t values
auto [levels, direction]=unicode::bidi_calc(types);
</pre>
<p>This provides the means to access the intermediate enum_bidi_types_t values that get calculated from the Unicode text string.</p>
<p><br/>
<b>Note</b>
<br/>
In all cases the std::u32string cannot be a temporary object, and it must remain in scope until <b>unicode::bidi_calc</b>() returns.</p>
<p>The optional setbnl() method uses <b>unicode_bidi_setbnl</b>(3) to replace paragraph separators with newline characters, in the unicode string. It requires the same unicode string that was passed to the constructor as a parameter (because the constructor takes a constant reference, but this method modifies the string.</p>

<p>•Several C functions provide a “dry-run” mode by passing a NULL pointer. The C++ API provides separate overloads, with and without the nullable parameter.</p>

<p>•Several C functions accept a nullable function pointer, with the NULL function pointer specifying no callback. The C++ functions have a std::function parameter with a default do-nothing closure.</p>

<p>•Several C functions accept two parameters, a Unicode character pointer and the embedding level buffer, and a single parameter that specifies the size of both. The equivalent C++ function takes two discrete parameters, a std::u32string_view and a std::vector and returns an int; a negative value if their sizes differ, and 0 if their sizes match, and the requested function completes. The <b>unicode::bidi_embed</b> overload that returns a std::u32string returns an empty string in case of a mismatch.</p>

<p>•<b>unicode::bidi_reorder</b> reorders the entire <i>string</i> and its <i>embedding_level</i>s by default. The optional <i>starting_pos</i> and <i>n</i> parameters limit the reordering to the indicated subset of the original string (specified as the starting position offset index, and the number of characters).</p>

<p>•<b>unicode::bidi_reorder</b>, <b>unicode::bidi_cleanup</b>, <b>unicode::bidi_logical_order</b>, <b>unicode::bidi_needs_embed</b> and <b>unicode::bidi_get_direction</b> take two optional parameters (defaulted values or overloaded) specifying an optional starting position and number of characters that define a subset of the original string that gets reordered, cleaned up, or has its direction determined.</p><p>This <b>unicode::bidi_cleanup</b> does not trim off the passed in string and embedding level buffer, since it affects only a subset of the string. The number of times the removed character callback gets invoked indicates how much the substring should be trimmed off.</p> 
<p>•<b>unicode::bidi_override</b> modifies the passed-in <i>string</i> as follows:</p>
<p>•<b>unicode::bidi_cleanup</b>() is applied with the specified, or defaulted, <i>cleanup_options</i></p>

<p>•Either the LRO or an RLO override marker gets prepended to the Unicode string, forcing the entire string to be interpreted in a single rendering direction, when processed by the Unicode bi-directional algorithm.</p>
<p><b>unicode::bidi_override</b> makes it possible to use a Unicode-aware application or algorithm in a context that only works with text that's always displayed in a fixed direction, allowing graceful handling of input containing bi-directional text.</p> <h3>unicode::literals namespace</h3> <pre>using namespace unicode::literals;
std::u32string foo(std::u32string bar)
{
	return bar + LRO;
}</pre> <p>This namespace contains the following constexpr definitions:</p>

<p>•char32_t arrays with literal Unicode character strings containing Unicode directional, isolate, and override markers, like LRO, RLO and others.</p>

<p>•CLEANUP_EXTRA, CLEANUP_BNL, and CLEANUP_CANONICAL options for <b>unicode::bidi_cleanup</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b>unicode_bidi</b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Unicode Bi-Directional algorithm</dd>
</dl>
<p>https://www.unicode.org/reports/tr9/tr9-51.html</p>
