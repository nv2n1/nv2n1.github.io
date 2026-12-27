---
title: "SDL_HINT_GDK_TEXTINPUT_TITLE(3)"
name: "sdl_hint_gdk_textinput_title"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_gdk_textinput_title/"
description: "SDL_HINT_GDK_TEXTINPUT_TITLE – This variable sets the title of the TextInput window on GDK platforms."
---

<p>SDL_HINT_GDK_TEXTINPUT_TITLE – This variable sets the title of the TextInput window on GDK platforms.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_GDK_TEXTINPUT_TITLE "SDL_GDK_TEXTINPUT_TITLE"</code></pre><h2>DESCRIPTION</h2>
<p>This hint is available only if <b>SDL_GDK_TEXTINPUT</b> defined.</p>
<p>This hint should be set before calling <b>SDL_StartTextInput</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
