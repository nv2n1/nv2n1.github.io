---
title: "SDL_HINT_GAMECONTROLLERTYPE(3)"
name: "sdl_hint_gamecontrollertype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_gamecontrollertype/"
description: "SDL_HINT_GAMECONTROLLERTYPE – A variable that overrides the automatic controller type detection."
---

<p>SDL_HINT_GAMECONTROLLERTYPE – A variable that overrides the automatic controller type detection.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_GAMECONTROLLERTYPE "SDL_GAMECONTROLLERTYPE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable should be comma separated entries, in the form: VID/PID=type</p>
<p>The VID and PID should be hexadecimal with exactly 4 digits, e.g. 0x00fd</p>
<p>This hint affects what low level protocol is used with the HIDAPI driver.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;Xbox360&quot;</p>
<p>• &quot;XboxOne&quot;</p>
<p>• &quot;PS3&quot;</p>
<p>• &quot;PS4&quot;</p>
<p>• &quot;PS5&quot;</p>
<p>• &quot;SwitchPro&quot;</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
