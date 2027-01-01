---
title: "unicode_emoji_extended_pictographic(3)"
name: "unicode_emoji_extended_pictographic"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_emoji_extended_pictographic/"
description: "unicode_emoji_extended_pictographic – look up unicode character's Unicode Emoji Classification"
---

<p>unicode_emoji_lookup, unicode_emoji, unicode_emoji_presentation, unicode_emoji_modifier, unicode_emoji_modifier_base, unicode_emoji_component, unicode_emoji_extended_pictographic – look up unicode character's Unicode Emoji Classification</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
unicode_emoji_t unicode_emoji_lookup(char32_t c);
int unicode_emoji(char32_t c);
int unicode_emoji_presentation(char32_t c);
int unicode_emoji_modifier(char32_t c);
int unicode_emoji_modifier_base(char32_t c);
int unicode_emoji_component(char32_t c);
int unicode_emoji_extended_pictographic(char32_t c);</code></pre><h2>DESCRIPTION</h2>
<p><b>unicode_emoji_lookup</b>() returns the unicode emoji properties of the specified character, as a bitmask of UNICODE_EMOJI flags, as defined in the header file. <b>unicode_emoji</b>(), <b>unicode_emoji_presentation</b>(), <b>unicode_emoji_modifier</b>(), <b>unicode_emoji_modifier_base</b>(), <b>unicode_emoji_component</b>(), and <b>unicode_emoji_extended_pictographic</b>() check whether the given character carries a specific emoji property. They return 0 if not, and non-0 if the specified character has the corresponding property.</p> <h2>SEE ALSO</h2>
<p><b>TR-51</b>[1], <b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>TR-51</dd>
</dl>
<p>https://www.unicode.org/reports/tr51/tr51-29.html</p>
