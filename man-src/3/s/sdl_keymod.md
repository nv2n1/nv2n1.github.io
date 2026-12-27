---
title: "SDL_Keymod(3)"
name: "sdl_keymod"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_keymod/"
description: "SDL_Keymod – Valid key modifiers (possibly OR'd together)."
---

<p>SDL_Keymod – Valid key modifiers (possibly OR'd together).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keycode.h&gt;
typedef Uint16 SDL_Keymod;
#define SDL_KMOD_NONE   0x0000u /**&lt; no modifier is applicable. */
#define SDL_KMOD_LSHIFT 0x0001u /**&lt; the left Shift key is down. */
#define SDL_KMOD_RSHIFT 0x0002u /**&lt; the right Shift key is down. */
#define SDL_KMOD_LEVEL5 0x0004u /**&lt; the Level 5 Shift key is down. */
#define SDL_KMOD_LCTRL  0x0040u /**&lt; the left Ctrl (Control) key is down. */
#define SDL_KMOD_RCTRL  0x0080u /**&lt; the right Ctrl (Control) key is down. */
#define SDL_KMOD_LALT   0x0100u /**&lt; the left Alt key is down. */
#define SDL_KMOD_RALT   0x0200u /**&lt; the right Alt key is down. */
#define SDL_KMOD_LGUI   0x0400u /**&lt; the left GUI key (often the Windows key) is down. */
#define SDL_KMOD_RGUI   0x0800u /**&lt; the right GUI key (often the Windows key) is down. */
#define SDL_KMOD_NUM    0x1000u /**&lt; the Num Lock key (may be located on an extended keypad) is down. */
#define SDL_KMOD_CAPS   0x2000u /**&lt; the Caps Lock key is down. */
#define SDL_KMOD_MODE   0x4000u /**&lt; the !AltGr key is down. */
#define SDL_KMOD_SCROLL 0x8000u /**&lt; the Scroll Lock key is down. */
#define SDL_KMOD_CTRL   (SDL_KMOD_LCTRL | SDL_KMOD_RCTRL)   /**&lt; Any Ctrl key is down. */
#define SDL_KMOD_SHIFT  (SDL_KMOD_LSHIFT | SDL_KMOD_RSHIFT) /**&lt; Any Shift key is down. */
#define SDL_KMOD_ALT    (SDL_KMOD_LALT | SDL_KMOD_RALT)     /**&lt; Any Alt key is down. */
#define SDL_KMOD_GUI    (SDL_KMOD_LGUI | SDL_KMOD_RGUI)     /**&lt; Any GUI key is down. */
#endif /* SDL_keycode_h_ */</code></pre><h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
