---
title: "SDL_strcasecmp(3)"
name: "sdl_strcasecmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strcasecmp/"
description: "SDL_strcasecmp – Compare two null-terminated UTF-8 strings, case-insensitively."
---

<p>SDL_strcasecmp – Compare two null-terminated UTF-8 strings, case-insensitively.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_strcasecmp(const char *str1, const char *str2);</code></pre><h2>DESCRIPTION</h2>
<p>This will work with Unicode strings, using a technique called &quot;case-folding&quot; to handle the vast majority of case-sensitive human languages regardless of system locale. It can deal with expanding values: a German Eszett character can compare against two ASCII 's' chars and be considered a match, for example. A notable exception: it does not handle the Turkish 'i' character; human language is complicated!</p>
<p>Since this handles Unicode, it expects the string to be well-formed UTF-8 and not a null-terminated string of arbitrary bytes. Bytes that are not valid UTF-8 are treated as Unicode character U+FFFD (REPLACEMENT CHARACTER), which is to say two strings of random bits may turn out to match if they convert to the same amount of replacement characters.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str1</i></dt> 
<dd>the first string to compare. NULL is not permitted!</dd> 
<dt><i>str2</i></dt> 
<dd>the second string to compare. NULL is not permitted!</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns less than zero if str1 is &quot;less than&quot; str2, greater than zero if str1 is &quot;greater than&quot; str2, and zero if the strings match exactly.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
