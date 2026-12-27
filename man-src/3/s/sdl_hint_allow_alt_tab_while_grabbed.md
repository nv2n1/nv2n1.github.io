---
title: "SDL_HINT_ALLOW_ALT_TAB_WHILE_GRABBED(3)"
name: "sdl_hint_allow_alt_tab_while_grabbed"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_allow_alt_tab_while_grabbed/"
description: "SDL_HINT_ALLOW_ALT_TAB_WHILE_GRABBED – Specify the behavior of Alt+Tab while the keyboard is grabbed."
---

<p>SDL_HINT_ALLOW_ALT_TAB_WHILE_GRABBED – Specify the behavior of Alt+Tab while the keyboard is grabbed.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_ALLOW_ALT_TAB_WHILE_GRABBED "SDL_ALLOW_ALT_TAB_WHILE_GRABBED"</code></pre><h2>DESCRIPTION</h2>
<p>By default, SDL emulates Alt+Tab functionality while the keyboard is grabbed and your window is full-screen. This prevents the user from getting stuck in your application if you've enabled keyboard grab.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: SDL will not handle Alt+Tab. Your application is responsible for handling Alt+Tab while the keyboard is grabbed.</p>
<p>• &quot;1&quot;: SDL will minimize your window when Alt+Tab is pressed (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
