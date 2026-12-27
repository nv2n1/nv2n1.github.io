---
title: "SDL_GetPreferredLocales(3)"
name: "sdl_getpreferredlocales"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getpreferredlocales/"
description: "SDL_GetPreferredLocales – Report the user's preferred locale."
---

<p>SDL_GetPreferredLocales – Report the user's preferred locale.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_locale.h&gt;
SDL_Locale ** SDL_GetPreferredLocales(int *count);</code></pre><h2>DESCRIPTION</h2>
<p>Returned language strings are in the format xx, where 'xx' is an ISO-639 language specifier (such as &quot;en&quot; for English, &quot;de&quot; for German, etc). Country strings are in the format YY, where &quot;YY&quot; is an ISO-3166 country code (such as &quot;US&quot; for the United States, &quot;CA&quot; for Canada, etc). Country might be NULL if there's no specific guidance on them (so you might get { &quot;en&quot;, &quot;US&quot; } for American English, but { &quot;en&quot;, NULL } means &quot;English language, generically&quot;). Language strings are never NULL, except to terminate the array.</p>
<p>Please note that not all of these strings are 2 characters; some are three or more.</p>
<p>The returned list of locales are in the order of the user's preference. For example, a German citizen that is fluent in US English and knows enough Japanese to navigate around Tokyo might have a list like: { &quot;de&quot;, &quot;en_US&quot;, &quot;jp&quot;, NULL }. Someone from England might prefer British English (where &quot;color&quot; is spelled &quot;colour&quot;, etc), but will settle for anything like it: { &quot;en_GB&quot;, &quot;en&quot;, NULL }.</p>
<p>This function returns NULL on error, including when the platform does not supply this information at all.</p>
<p>This might be a &quot;slow&quot; call that has to query the operating system. It's best to ask for this once and save the results. However, this list can change, usually because the user has changed a system preference outside of your program; SDL will send an <b>SDL_EVENT_LOCALE_CHANGED</b> event in this case, if possible, and you can call this function again to get an updated copy of preferred locales.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of locales returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a NULL terminated array of locale pointers, or NULL on failure; call <b>SDL_GetError</b>() for more information. This is a single allocation that should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
