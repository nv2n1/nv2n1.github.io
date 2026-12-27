---
title: "SDL_Locale(3)"
name: "sdl_locale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_locale/"
description: "SDL_Locale – A struct to provide locale data."
---

<p>SDL_Locale – A struct to provide locale data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_locale.h&gt;
typedef struct SDL_Locale
{
    const char *language;  /**&lt; A language name, like "en" for English. */
    const char *country;  /**&lt; A country, like "US" for America. Can be NULL. */
} SDL_Locale;</code></pre><h2>DESCRIPTION</h2>
<p>Locale data is split into a spoken language, like English, and an optional country, like Canada. The language will be in ISO-639 format (so English would be &quot;en&quot;), and the country, if not NULL, will be an ISO-3166 country code (so Canada would be &quot;CA&quot;).</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetPreferredLocales</b>(3)</p>
