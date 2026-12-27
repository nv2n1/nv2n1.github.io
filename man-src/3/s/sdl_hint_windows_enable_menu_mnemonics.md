---
title: "SDL_HINT_WINDOWS_ENABLE_MENU_MNEMONICS(3)"
name: "sdl_hint_windows_enable_menu_mnemonics"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_windows_enable_menu_mnemonics/"
description: "SDL_HINT_WINDOWS_ENABLE_MENU_MNEMONICS – A variable controlling whether menus can be opened with their keyboard shortcut (Alt+mnemonic)."
---

<p>SDL_HINT_WINDOWS_ENABLE_MENU_MNEMONICS – A variable controlling whether menus can be opened with their keyboard shortcut (Alt+mnemonic).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOWS_ENABLE_MENU_MNEMONICS "SDL_WINDOWS_ENABLE_MENU_MNEMONICS"</code></pre><h2>DESCRIPTION</h2>
<p>If the mnemonics are enabled, then menus can be opened by pressing the Alt key and the corresponding mnemonic (for example, Alt+F opens the File menu). However, in case an invalid mnemonic is pressed, Windows makes an audible beep to convey that nothing happened. This is true even if the window has no menu at all!</p>
<p>Because most SDL applications don't have menus, and some want to use the Alt key for other purposes, SDL disables mnemonics (and the beeping) by default.</p>
<p>Note: This also affects keyboard events: with mnemonics enabled, when a menu is opened from the keyboard, you will not receive a KEYUP event for the mnemonic key, and <i>might</i> not receive one for Alt.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Alt+mnemonic does nothing, no beeping. (default)</p>
<p>• &quot;1&quot;: Alt+mnemonic opens menus, invalid mnemonics produce a beep.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
