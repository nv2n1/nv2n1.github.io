---
title: "SDL_InitState(3)"
name: "sdl_initstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_initstate/"
description: "SDL_InitState – A structure used for thread-safe initialization and shutdown."
---

<p>SDL_InitState – A structure used for thread-safe initialization and shutdown.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
typedef struct SDL_InitState
{
    SDL_AtomicInt status;
    SDL_ThreadID thread;
    void *reserved;
} SDL_InitState;</code></pre><h2>DESCRIPTION</h2>
<p>Here is an example of using this:</p>

<dl> 
 
<dd> <pre>   static SDL_InitState init;
   bool InitSystem(void)
   {
       if (!SDL_ShouldInit(&amp;init)) {
           // The system is initialized
           return true;
       }
       // At this point, you should not leave this function without calling SDL_SetInitialized()
       bool initialized = DoInitTasks();
       SDL_SetInitialized(&amp;init, initialized);
       return initialized;
   }
   bool UseSubsystem(void)
   {
       if (SDL_ShouldInit(&amp;init)) {
           // Error, the subsystem isn't initialized
           SDL_SetInitialized(&amp;init, false);
           return false;
       }
       // Do work using the initialized subsystem
       return true;
   }
   void QuitSystem(void)
   {
       if (!SDL_ShouldQuit(&amp;init)) {
           // The system is not initialized
           return;
       }
       // At this point, you should not leave this function without calling SDL_SetInitialized()
       DoQuitTasks();
       SDL_SetInitialized(&amp;init, false);
   }
    </pre> </dd>
</dl>
<p>Note that this doesn't protect any resources created during initialization, or guarantee that nobody is using those resources during cleanup. You should use other mechanisms to protect those, if that's a concern for your code.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
