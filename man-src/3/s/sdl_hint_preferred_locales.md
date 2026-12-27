---
title: "SDL_HINT_PREFERRED_LOCALES(3)"
name: "sdl_hint_preferred_locales"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_preferred_locales/"
description: "SDL_HINT_PREFERRED_LOCALES – Override for SDL_GetPreferredLocales()."
---

<p>SDL_HINT_PREFERRED_LOCALES – Override for <b>SDL_GetPreferredLocales</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_PREFERRED_LOCALES "SDL_PREFERRED_LOCALES"</code></pre><h2>DESCRIPTION</h2>
<p>If set, this will be favored over anything the OS might report for the user's preferred locales. Changing this hint at runtime will not generate a <b>SDL_EVENT_LOCALE_CHANGED</b> event (but if you can change the hint, you can push your own event, if you want).</p>
<p>The format of this hint is a comma-separated list of language and locale, combined with an underscore, as is a common format: &quot;en_GB&quot;. Locale is optional: &quot;en&quot;. So you might have a list like this: &quot;en_GB,jp,es_PT&quot;</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
