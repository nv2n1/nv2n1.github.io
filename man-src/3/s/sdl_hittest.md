---
title: "SDL_HitTest(3)"
name: "sdl_hittest"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hittest/"
description: "SDL_HitTest – Callback used for hit-testing."
---

<p>SDL_HitTest – Callback used for hit-testing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
typedef SDL_HitTestResult (SDLCALL *SDL_HitTest)(SDL_Window *win, const SDL_Point *area, void *data);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>win</i></dt> 
<dd>the <b>SDL_Window</b> where hit-testing was set on.</dd> 
<dt><i>area</i></dt> 
<dd>an <b>SDL_Point</b> which should be hit-tested.</dd> 
<dt><i>data</i></dt> 
<dd>what was passed as <b>callback_data</b> to <b>SDL_SetWindowHitTest</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_HitTestResult</b> value.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowHitTest</b>(3)</p>
