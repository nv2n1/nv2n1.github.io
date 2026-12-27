---
title: "SDL_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED(3)"
name: "sdl_elf_note_dlopen_priority_required"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_elf_note_dlopen_priority_required/"
description: "SDL_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED – Use this macro with SDL_ELF_NOTE_DLOPEN() to note that a dynamic shared library dependency is required."
---

<p>SDL_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED – Use this macro with <b>SDL_ELF_NOTE_DLOPEN</b>() to note that a dynamic shared library dependency is required.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_dlopennote.h&gt;
#define SDL_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED    "required"</code></pre><h2>DESCRIPTION</h2>
<p>Core functionality needs the dependency, the binary will not work if it cannot be found.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ELF_NOTE_DLOPEN</b>(3), <b>SDL_ELF_NOTE_DLOPEN_PRIORITY_SUGGESTED</b>(3), <b>SDL_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED</b>(3)</p>
