---
title: "SDL_hid_get_indexed_string(3)"
name: "sdl_hid_get_indexed_string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_get_indexed_string/"
description: "SDL_hid_get_indexed_string – Get a string from a HID device, based on its string index."
---

<p>SDL_hid_get_indexed_string – Get a string from a HID device, based on its string index.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
int SDL_hid_get_indexed_string(SDL_hid_device *dev, int string_index, wchar_t *string, size_t maxlen);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dev</i></dt> 
<dd>a device handle returned from <b>SDL_hid_open</b>().  </dd> 
<dt><i>string_index</i></dt> 
<dd>the index of the string to get.</dd> 
<dt><i>string</i></dt> 
<dd>a wide string buffer to put the data into.</dd> 
<dt><i>maxlen</i></dt> 
<dd>the length of the buffer in multiples of wchar_t.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success or a negative error code on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
