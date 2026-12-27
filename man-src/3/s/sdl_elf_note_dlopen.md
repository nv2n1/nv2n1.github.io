---
title: "SDL_ELF_NOTE_DLOPEN(3)"
name: "sdl_elf_note_dlopen"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_elf_note_dlopen/"
description: "SDL_ELF_NOTE_DLOPEN – Add a note that your application has dynamic shared library dependencies."
---

<p>SDL_ELF_NOTE_DLOPEN – Add a note that your application has dynamic shared library dependencies.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_dlopennote.h&gt;
#define SDL_ELF_NOTE_DLOPEN(feature, description, priority, ...) \
    SDL_ELF_NOTE_INTERNAL(                                       \
        "[{\"feature\":\"" feature                               \
        "\",\"description\":\"" description                      \
        "\",\"priority\":\"" priority                            \
        "\",\"soname\":" SDL_DLNOTE_JSON_ARRAY(__VA_ARGS__) "}]",   \
        SDL_DLNOTE_UNIQUE_NAME);</code></pre><h2>DESCRIPTION</h2>
<p>You can do this by adding the following to the global scope:</p>

<dl> 
 
<dd> <pre>SDL_ELF_NOTE_DLOPEN(
    &quot;png&quot;,
    &quot;Support for loading PNG images using libpng (required for APNG)&quot;,
    SDL_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED,
    &quot;libpng12.so.0&quot;
)
    </pre> </dd>
</dl>
<p>A trailing semicolon is not needed.</p>
<p>Or if you support multiple versions of a library, you can list them:</p>

<dl> 
 
<dd> <pre>// Our app supports SDL1, SDL2, and SDL3 by dynamically loading them
SDL_ELF_NOTE_DLOPEN(
    &quot;SDL&quot;,
    &quot;Create windows through SDL video backend&quot;,
    SDL_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED
    &quot;libSDL-1.2.so.0&quot;, &quot;libSDL2-2.0.so.0&quot;, &quot;libSDL3.so.0&quot;
)
    </pre> </dd>
</dl>
<p>This macro is not available for compilers that do not support variadic macro's.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ELF_NOTE_DLOPEN_PRIORITY_SUGGESTED</b>(3), <b>SDL_ELF_NOTE_DLOPEN_PRIORITY_RECOMMENDED</b>(3), <b>SDL_ELF_NOTE_DLOPEN_PRIORITY_REQUIRED</b>(3)</p>
