---
title: "SDL_UnlockSpinlock(3)"
name: "sdl_unlockspinlock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unlockspinlock/"
description: "SDL_UnlockSpinlock – Unlock a spin lock by setting it to 0."
---

<p>SDL_UnlockSpinlock – Unlock a spin lock by setting it to 0.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
void SDL_UnlockSpinlock(SDL_SpinLock *lock);</code></pre><h2>DESCRIPTION</h2>
<p>Always returns immediately.</p>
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
<p><b>SDL_LockSpinlock</b>(3), <b>SDL_TryLockSpinlock</b>(3)</p>
