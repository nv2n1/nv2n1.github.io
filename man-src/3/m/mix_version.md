---
title: "MIX_Version(3)"
name: "mix_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_version/"
description: "MIX_Version – Get the version of SDL_mixer that is linked against your program."
---

<p>MIX_Version – Get the version of SDL_mixer that is linked against your program.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
int MIX_Version(void);</code></pre><h2>DESCRIPTION</h2>
<p>If you are linking to SDL_mixer dynamically, then it is possible that the current version will be different than the version you compiled against. This function returns the current version, while <b>SDL_MIXER_VERSION</b> is the version you compiled with.</p>
<p>This function may be called safely at any time, even before <b>MIX_Init</b>().</p>
 <h2>RETURN VALUE</h2>
<p>Returns the version of the linked library.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_MIXER_VERSION</b>(3)</p>
