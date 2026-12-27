---
title: "SDL_HINT_IOS_HIDE_HOME_INDICATOR(3)"
name: "sdl_hint_ios_hide_home_indicator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_ios_hide_home_indicator/"
description: "SDL_HINT_IOS_HIDE_HOME_INDICATOR – A variable controlling whether the home indicator bar on iPhone X and later should be hidden."
---

<p>SDL_HINT_IOS_HIDE_HOME_INDICATOR – A variable controlling whether the home indicator bar on iPhone X and later should be hidden.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_IOS_HIDE_HOME_INDICATOR "SDL_IOS_HIDE_HOME_INDICATOR"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: The indicator bar is not hidden. (default for windowed applications)</p>
<p>• &quot;1&quot;: The indicator bar is hidden and is shown when the screen is touched (useful for movie playback applications).</p>
<p>• &quot;2&quot;: The indicator bar is dim and the first swipe makes it visible and the second swipe performs the &quot;home&quot; action. (default for fullscreen applications)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
