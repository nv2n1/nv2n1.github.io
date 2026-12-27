---
title: "SDL_HINT_GDK_TEXTINPUT_DEFAULT_TEXT(3)"
name: "sdl_hint_gdk_textinput_default_text"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_gdk_textinput_default_text/"
description: "SDL_HINT_GDK_TEXTINPUT_DEFAULT_TEXT – This variable sets the default text of the TextInput window on GDK platforms."
---

<p>SDL_HINT_GDK_TEXTINPUT_DEFAULT_TEXT – This variable sets the default text of the TextInput window on GDK platforms.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_GDK_TEXTINPUT_DEFAULT_TEXT "SDL_GDK_TEXTINPUT_DEFAULT_TEXT"</code></pre><h2>DESCRIPTION</h2>
<p>This hint is available only if <b>SDL_GDK_TEXTINPUT</b> defined.</p>
<p>This hint should be set before calling <b>SDL_StartTextInput</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
