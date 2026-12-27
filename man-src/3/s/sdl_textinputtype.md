---
title: "SDL_TextInputType(3)"
name: "sdl_textinputtype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_textinputtype/"
description: "SDL_TextInputType – Text input type."
---

<p>SDL_TextInputType – Text input type.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
typedef enum SDL_TextInputType
{
    SDL_TEXTINPUT_TYPE_TEXT,                        /**&lt; The input is text */
    SDL_TEXTINPUT_TYPE_TEXT_NAME,                   /**&lt; The input is a person's name */
    SDL_TEXTINPUT_TYPE_TEXT_EMAIL,                  /**&lt; The input is an e-mail address */
    SDL_TEXTINPUT_TYPE_TEXT_USERNAME,               /**&lt; The input is a username */
    SDL_TEXTINPUT_TYPE_TEXT_PASSWORD_HIDDEN,        /**&lt; The input is a secure password that is hidden */
    SDL_TEXTINPUT_TYPE_TEXT_PASSWORD_VISIBLE,       /**&lt; The input is a secure password that is visible */
    SDL_TEXTINPUT_TYPE_NUMBER,                      /**&lt; The input is a number */
    SDL_TEXTINPUT_TYPE_NUMBER_PASSWORD_HIDDEN,      /**&lt; The input is a secure PIN that is hidden */
    SDL_TEXTINPUT_TYPE_NUMBER_PASSWORD_VISIBLE      /**&lt; The input is a secure PIN that is visible */
} SDL_TextInputType;</code></pre><h2>DESCRIPTION</h2>
<p>These are the valid values for <b>SDL_PROP_TEXTINPUT_TYPE_NUMBER</b>. Not every value is valid on every platform, but where a value isn't supported, a reasonable fallback will be used.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StartTextInputWithProperties</b>(3)</p>
