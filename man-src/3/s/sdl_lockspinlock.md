---
title: "SDL_LockSpinlock(3)"
name: "sdl_lockspinlock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_lockspinlock/"
description: "SDL_LockSpinlock – Lock a spin lock by setting it to a non-zero value."
---

<p>SDL_LockSpinlock – Lock a spin lock by setting it to a non-zero value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
void SDL_LockSpinlock(SDL_SpinLock *lock);</code></pre><h2>DESCRIPTION</h2>
<p><b>Please note that spinlocks are dangerous if you don't know what you're doing. Please be careful using any sort of spinlock!</b></p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>lock</i></dt> 
<dd>a pointer to a lock variable.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_TryLockSpinlock</b>(3), <b>SDL_UnlockSpinlock</b>(3)</p>
