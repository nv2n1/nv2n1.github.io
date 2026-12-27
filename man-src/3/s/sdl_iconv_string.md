---
title: "SDL_iconv_string(3)"
name: "sdl_iconv_string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iconv_string/"
description: "SDL_iconv_string – Helper function to convert a string's encoding in one call."
---

<p>SDL_iconv_string – Helper function to convert a string's encoding in one call.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
char * SDL_iconv_string(const char *tocode,
                   const char *fromcode,
                   const char *inbuf,
                   size_t inbytesleft);</code></pre><h2>DESCRIPTION</h2>
<p>This function converts a buffer or string between encodings in one pass.</p>
<p>The string does not need to be NULL-terminated; this function operates on the number of bytes specified in <b>inbytesleft</b> whether there is a NULL character anywhere in the buffer.</p>
<p>The returned string is owned by the caller, and should be passed to <b>SDL_free</b> when no longer needed.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>tocode</i></dt> 
<dd>the character encoding of the output string. Examples are &quot;UTF-8&quot;, &quot;UCS-4&quot;, etc.</dd> 
<dt><i>fromcode</i></dt> 
<dd>the character encoding of data in <b>inbuf</b>.  </dd> 
<dt><i>inbuf</i></dt> 
<dd>the string to convert to a different encoding.</dd> 
<dt><i>inbytesleft</i></dt> 
<dd>the size of the input string _in bytes_.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new string, converted to the new encoding, or NULL on error.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_iconv_open</b>(3), <b>SDL_iconv_close</b>(3), <b>SDL_iconv</b>(3)</p>
