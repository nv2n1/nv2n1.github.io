---
title: "SDL_HINT_LOGGING(3)"
name: "sdl_hint_logging"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_logging/"
description: "SDL_HINT_LOGGING – A variable controlling the default SDL log levels."
---

<p>SDL_HINT_LOGGING – A variable controlling the default SDL log levels.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_LOGGING "SDL_LOGGING"</code></pre><h2>DESCRIPTION</h2>
<p>This variable is a comma separated set of category=level tokens that define the default logging levels for SDL applications.</p>
<p>The category can be a numeric category, one of &quot;app&quot;, &quot;error&quot;, &quot;assert&quot;, &quot;system&quot;, &quot;audio&quot;, &quot;video&quot;, &quot;render&quot;, &quot;input&quot;, &quot;test&quot;, or <b>*</b> for any unspecified category.</p>
<p>The level can be a numeric level, one of &quot;verbose&quot;, &quot;debug&quot;, &quot;info&quot;, &quot;warn&quot;, &quot;error&quot;, &quot;critical&quot;, or &quot;quiet&quot; to disable that category.</p>
<p>You can omit the category if you want to set the logging level for all categories.</p>
<p>If this hint isn't set, the default log levels are equivalent to:</p>
<p><b>app=info,assert=warn,test=verbose,*=error</b></p>
<p>If the <b>DEBUG_INVOCATION</b> environment variable is set to &quot;1&quot;, the default log levels are equivalent to:</p>
<p><b>assert=warn,test=verbose,*=debug</b></p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
