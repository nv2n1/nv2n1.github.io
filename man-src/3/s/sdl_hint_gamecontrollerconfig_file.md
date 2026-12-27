---
title: "SDL_HINT_GAMECONTROLLERCONFIG_FILE(3)"
name: "sdl_hint_gamecontrollerconfig_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_gamecontrollerconfig_file/"
description: "SDL_HINT_GAMECONTROLLERCONFIG_FILE – A variable that lets you provide a file with extra gamecontroller db entries."
---

<p>SDL_HINT_GAMECONTROLLERCONFIG_FILE – A variable that lets you provide a file with extra gamecontroller db entries.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_GAMECONTROLLERCONFIG_FILE "SDL_GAMECONTROLLERCONFIG_FILE"</code></pre><h2>DESCRIPTION</h2>
<p>The file should contain lines of gamecontroller config data, see <b>SDL_gamepad</b>.h</p>
<p>You can update mappings after SDL is initialized with <b>SDL_GetGamepadMappingForGUID</b>() and <b>SDL_AddGamepadMapping</b>()</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
