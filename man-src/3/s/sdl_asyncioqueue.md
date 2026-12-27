---
title: "SDL_AsyncIOQueue(3)"
name: "sdl_asyncioqueue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_asyncioqueue/"
description: "SDL_AsyncIOQueue – A queue of completed asynchronous I/O tasks."
---

<p>SDL_AsyncIOQueue – A queue of completed asynchronous I/O tasks.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
typedef struct SDL_AsyncIOQueue SDL_AsyncIOQueue;</code></pre><h2>DESCRIPTION</h2>
<p>When starting an asynchronous operation, you specify a queue for the new task. A queue can be asked later if any tasks in it have completed, allowing an app to manage multiple pending tasks in one place, in whatever order they complete.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateAsyncIOQueue</b>(3), <b>SDL_ReadAsyncIO</b>(3), <b>SDL_WriteAsyncIO</b>(3), <b>SDL_GetAsyncIOResult</b>(3), <b>SDL_WaitAsyncIOResult</b>(3)</p>
