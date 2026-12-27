---
title: "SDL_strcasestr(3)"
name: "sdl_strcasestr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strcasestr/"
description: "SDL_strcasestr – Search a UTF-8 string for the first instance of a specific substring, case-insensitively."
---

<p>SDL_strcasestr – Search a UTF-8 string for the first instance of a specific substring, case-insensitively.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
char * SDL_strcasestr(const char *haystack, const char *needle);</code></pre><h2>DESCRIPTION</h2>
<p>This will work with Unicode strings, using a technique called &quot;case-folding&quot; to handle the vast majority of case-sensitive human languages regardless of system locale. It can deal with expanding values: a German Eszett character can compare against two ASCII 's' chars and be considered a match, for example. A notable exception: it does not handle the Turkish 'i' character; human language is complicated!</p>
<p>Since this handles Unicode, it expects the strings to be well-formed UTF-8 and not a null-terminated string of arbitrary bytes. Bytes that are not valid UTF-8 are treated as Unicode character U+FFFD (REPLACEMENT CHARACTER), which is to say two strings of random bits may turn out to match if they convert to the same amount of replacement characters.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haystack</i></dt> 
<dd>the string to search. Must not be NULL.</dd> 
<dt><i>needle</i></dt> 
<dd>the string to search for. Must not be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the first instance of <b>needle</b> in the string, or NULL if not found.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
