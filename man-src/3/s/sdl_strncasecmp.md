---
title: "SDL_strncasecmp(3)"
name: "sdl_strncasecmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strncasecmp/"
description: "SDL_strncasecmp – Compare two UTF-8 strings, case-insensitively, up to a number of bytes."
---

<p>SDL_strncasecmp – Compare two UTF-8 strings, case-insensitively, up to a number of bytes.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_strncasecmp(const char *str1, const char *str2, size_t maxlen);</code></pre><h2>DESCRIPTION</h2>
<p>This will work with Unicode strings, using a technique called &quot;case-folding&quot; to handle the vast majority of case-sensitive human languages regardless of system locale. It can deal with expanding values: a German Eszett character can compare against two ASCII 's' chars and be considered a match, for example. A notable exception: it does not handle the Turkish 'i' character; human language is complicated!</p>
<p>Since this handles Unicode, it expects the string to be well-formed UTF-8 and not a null-terminated string of arbitrary bytes. Bytes that are not valid UTF-8 are treated as Unicode character U+FFFD (REPLACEMENT CHARACTER), which is to say two strings of random bits may turn out to match if they convert to the same amount of replacement characters.</p>
<p>Note that while this function is intended to be used with UTF-8, <b>maxlen</b> specifies a _byte_ limit! If the limit lands in the middle of a multi-byte UTF-8 sequence, it may convert a portion of the final character to one or more Unicode character U+FFFD (REPLACEMENT CHARACTER) so as not to overflow a buffer.</p>
<p><b>maxlen</b> specifies a maximum number of bytes to compare; if the strings match to this number of bytes (or both have matched to a null-terminator character before this number of bytes), they will be considered equal.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str1</i></dt> 
<dd>the first string to compare. NULL is not permitted!</dd> 
<dt><i>str2</i></dt> 
<dd>the second string to compare. NULL is not permitted!</dd> 
<dt><i>maxlen</i></dt> 
<dd>the maximum number of bytes to compare.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns less than zero if str1 is &quot;less than&quot; str2, greater than zero if str1 is &quot;greater than&quot; str2, and zero if the strings match exactly.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
