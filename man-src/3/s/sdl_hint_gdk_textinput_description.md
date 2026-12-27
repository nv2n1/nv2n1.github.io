---
title: "SDL_HINT_GDK_TEXTINPUT_DESCRIPTION(3)"
name: "sdl_hint_gdk_textinput_description"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_gdk_textinput_description/"
description: "SDL_HINT_GDK_TEXTINPUT_DESCRIPTION – This variable sets the description of the TextInput window on GDK platforms."
---

<p>SDL_HINT_GDK_TEXTINPUT_DESCRIPTION – This variable sets the description of the TextInput window on GDK platforms.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_GDK_TEXTINPUT_DESCRIPTION "SDL_GDK_TEXTINPUT_DESCRIPTION"</code></pre><h2>DESCRIPTION</h2>
<p>This hint is available only if <b>SDL_GDK_TEXTINPUT</b> defined.</p>
<p>This hint should be set before calling <b>SDL_StartTextInput</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
