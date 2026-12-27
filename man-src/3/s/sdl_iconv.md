---
title: "SDL_iconv(3)"
name: "sdl_iconv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iconv/"
description: "SDL_iconv – This function converts text between encodings, reading from and writing to a buffer."
---

<p>SDL_iconv – This function converts text between encodings, reading from and writing to a buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
size_t SDL_iconv(SDL_iconv_t cd, const char **inbuf,
             size_t *inbytesleft, char **outbuf,
             size_t *outbytesleft);
#define SDL_ICONV_ERROR     (size_t)-1  /**&lt; Generic error. Check SDL_GetError()? */
#define SDL_ICONV_E2BIG     (size_t)-2  /**&lt; Output buffer was too small. */
#define SDL_ICONV_EILSEQ    (size_t)-3  /**&lt; Invalid input sequence was encountered. */
#define SDL_ICONV_EINVAL    (size_t)-4  /**&lt; Incomplete input sequence was encountered. */</code></pre><h2>DESCRIPTION</h2>
<p>It returns the number of successful conversions on success. On error, <b>SDL_ICONV_E2BIG</b> is returned when the output buffer is too small, or <b>SDL_ICONV_EILSEQ</b> is returned when an invalid input sequence is encountered, or <b>SDL_ICONV_EINVAL</b> is returned when an incomplete input sequence is encountered.</p>
<p>On exit:</p>
<p>• inbuf will point to the beginning of the next multibyte sequence. On error, this is the location of the problematic input sequence. On success, this is the end of the input sequence.</p>
<p>• inbytesleft will be set to the number of bytes left to convert, which will be 0 on success.</p>
<p>• outbuf will point to the location where to store the next output byte.</p>
<p>• outbytesleft will be set to the number of bytes left in the output buffer.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>cd</i></dt> 
<dd>The character set conversion context, created in <b>SDL_iconv_open</b>().  </dd> 
<dt><i>inbuf</i></dt> 
<dd>Address of variable that points to the first character of the input sequence.</dd> 
<dt><i>inbytesleft</i></dt> 
<dd>The number of bytes in the input buffer.</dd> 
<dt><i>outbuf</i></dt> 
<dd>Address of variable that points to the output buffer.</dd> 
<dt><i>outbytesleft</i></dt> 
<dd>The number of bytes in the output buffer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of conversions on success, or a negative error code.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_iconv_t</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_iconv_open</b>(3), <b>SDL_iconv_close</b>(3), <b>SDL_iconv_string</b>(3)</p>
