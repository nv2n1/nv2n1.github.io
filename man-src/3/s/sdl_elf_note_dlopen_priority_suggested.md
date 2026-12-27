---
title: "SDL_ELF_NOTE_DLOPEN_PRIORITY_SUGGESTED(3)"
name: "sdl_elf_note_dlopen_priority_suggested"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_elf_note_dlopen_priority_suggested/"
description: "SDL_ELF_NOTE_DLOPEN_PRIORITY_SUGGESTED – Use this macro with SDL_ELF_NOTE_DLOPEN() to note that a dynamic shared library dependency is optional."
---

<p>SDL_ELF_NOTE_DLOPEN_PRIORITY_SUGGESTED – Use this macro with <b>SDL_ELF_NOTE_DLOPEN</b>() to note that a dynamic shared library dependency is optional.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_dlopennote.h&gt;
#define SDL_ELF_NOTE_DLOPEN_PRIORITY_SUGGESTED   "suggested"</code></pre><h2>DESCRIPTION</h2>
<p>Optional functionality uses the dependency, the binary will work and the dependency is only needed for full-featured installations.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ELF_NOTE_DLOPEN</b>(3), <b>SDL_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED</b>(3), <b>SDL_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED</b>(3)</p>
