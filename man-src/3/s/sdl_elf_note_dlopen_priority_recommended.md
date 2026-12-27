---
title: "SDL_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED(3)"
name: "sdl_elf_note_dlopen_priority_recommended"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_elf_note_dlopen_priority_recommended/"
description: "SDL_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED – Use this macro with SDL_ELF_NOTE_DLOPEN() to note that a dynamic shared library dependency is recommended."
---

<p>SDL_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED – Use this macro with <b>SDL_ELF_NOTE_DLOPEN</b>() to note that a dynamic shared library dependency is recommended.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_dlopennote.h&gt;
#define SDL_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED "recommended"</code></pre><h2>DESCRIPTION</h2>
<p>Important functionality needs the dependency, the binary will work but in most cases the dependency should be provided.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ELF_NOTE_DLOPEN</b>(3), <b>SDL_ELF_NOTE_DLOPEN_PRIORITY_SUGGESTED</b>(3), <b>SDL_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED</b>(3)</p>
