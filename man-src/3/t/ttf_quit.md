---
title: "TTF_Quit(3)"
name: "ttf_quit"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_quit/"
description: "TTF_Quit – Deinitialize SDL_ttf."
---

<p>TTF_Quit – Deinitialize SDL_ttf.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_Quit(void);</code></pre><h2>DESCRIPTION</h2>
<p>You must call this when done with the library, to free internal resources. It is safe to call this when the library isn't initialized, as it will just return immediately.</p>
<p>Once you have as many quit calls as you have had successful calls to</p>
<p><b>TTF_Init</b> , the library will actually deinitialize.</p>
<p>Please note that this does not automatically close any fonts that are still open at the time of deinitialization, and it is possibly not safe to close them afterwards, as parts of the library will no longer be initialized to deal with it. A well-written program should call</p>
<p><b>TTF_CloseFont</b> () on any open fonts before calling this function!</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
