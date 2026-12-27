---
title: "SDL_Capitalization(3)"
name: "sdl_capitalization"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_capitalization/"
description: "SDL_Capitalization – Auto capitalization type."
---

<p>SDL_Capitalization – Auto capitalization type.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
typedef enum SDL_Capitalization
{
    SDL_CAPITALIZE_NONE,        /**&lt; No auto-capitalization will be done */
    SDL_CAPITALIZE_SENTENCES,   /**&lt; The first letter of sentences will be capitalized */
    SDL_CAPITALIZE_WORDS,       /**&lt; The first letter of words will be capitalized */
    SDL_CAPITALIZE_LETTERS      /**&lt; All letters will be capitalized */
} SDL_Capitalization;</code></pre><h2>DESCRIPTION</h2>
<p>These are the valid values for <b>SDL_PROP_TEXTINPUT_CAPITALIZATION_NUMBER</b>. Not every value is valid on every platform, but where a value isn't supported, a reasonable fallback will be used.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StartTextInputWithProperties</b>(3)</p>
