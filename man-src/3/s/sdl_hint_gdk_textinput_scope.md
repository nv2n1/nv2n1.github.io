---
title: "SDL_HINT_GDK_TEXTINPUT_SCOPE(3)"
name: "sdl_hint_gdk_textinput_scope"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_gdk_textinput_scope/"
description: "SDL_HINT_GDK_TEXTINPUT_SCOPE – This variable sets the input scope of the TextInput window on GDK platforms."
---

<p>SDL_HINT_GDK_TEXTINPUT_SCOPE – This variable sets the input scope of the TextInput window on GDK platforms.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_GDK_TEXTINPUT_SCOPE "SDL_GDK_TEXTINPUT_SCOPE"</code></pre><h2>DESCRIPTION</h2>
<p>Set this hint to change the XGameUiTextEntryInputScope value that will be passed to the window creation function. The value must be a stringified integer, for example &quot;0&quot; for XGameUiTextEntryInputScope::Default.</p>
<p>This hint is available only if <b>SDL_GDK_TEXTINPUT</b> defined.</p>
<p>This hint should be set before calling <b>SDL_StartTextInput</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
