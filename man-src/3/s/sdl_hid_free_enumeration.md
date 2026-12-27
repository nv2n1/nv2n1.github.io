---
title: "SDL_hid_free_enumeration(3)"
name: "sdl_hid_free_enumeration"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_free_enumeration/"
description: "SDL_hid_free_enumeration – Free an enumeration linked list."
---

<p>SDL_hid_free_enumeration – Free an enumeration linked list.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
void SDL_hid_free_enumeration(SDL_hid_device_info *devs);</code></pre><h2>DESCRIPTION</h2>
<p>This function frees a linked list created by <b>SDL_hid_enumerate</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devs</i></dt> 
<dd>pointer to a list of struct_device returned from <b>SDL_hid_enumerate</b>().  </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
