---
title: "SDL_wcsncasecmp(3)"
name: "sdl_wcsncasecmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_wcsncasecmp/"
description: "SDL_wcsncasecmp – Compare two wide strings, case-insensitively, up to a number of wchar_t."
---

<p>SDL_wcsncasecmp – Compare two wide strings, case-insensitively, up to a number of wchar_t.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_wcsncasecmp(const wchar_t *str1, const wchar_t *str2, size_t maxlen);</code></pre><h2>DESCRIPTION</h2>
<p>This will work with Unicode strings, using a technique called &quot;case-folding&quot; to handle the vast majority of case-sensitive human languages regardless of system locale. It can deal with expanding values: a German Eszett character can compare against two ASCII 's' chars and be considered a match, for example. A notable exception: it does not handle the Turkish 'i' character; human language is complicated!</p>
<p>Depending on your platform, &quot;wchar_t&quot; might be 2 bytes, and expected to be UTF-16 encoded (like Windows), or 4 bytes in UTF-32 format. Since this handles Unicode, it expects the string to be well-formed and not a null-terminated string of arbitrary bytes. Characters that are not valid UTF-16 (or UTF-32) are treated as Unicode character U+FFFD (REPLACEMENT CHARACTER), which is to say two strings of random bits may turn out to match if they convert to the same amount of replacement characters.</p>
<p>Note that while this function might deal with variable-sized characters, <b>maxlen</b> specifies a _wchar_ limit! If the limit lands in the middle of a multi-byte UTF-16 sequence, it may convert a portion of the final character to one or more Unicode character U+FFFD (REPLACEMENT CHARACTER) so as not to overflow a buffer.</p>
<p><b>maxlen</b> specifies a maximum number of wchar_t values to compare; if the strings match to this number of wchar_t (or both have matched to a null-terminator character before this number of bytes), they will be considered equal.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str1</i></dt> 
<dd>the first string to compare. NULL is not permitted!</dd> 
<dt><i>str2</i></dt> 
<dd>the second string to compare. NULL is not permitted!</dd> 
<dt><i>maxlen</i></dt> 
<dd>the maximum number of wchar_t values to compare.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns less than zero if str1 is &quot;less than&quot; str2, greater than zero if str1 is &quot;greater than&quot; str2, and zero if the strings match exactly.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
