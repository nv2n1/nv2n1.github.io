---
title: "MIX_UnlockMixer(3)"
name: "mix_unlockmixer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_unlockmixer/"
description: "MIX_UnlockMixer – Unlock a mixer previously locked by a call to MIX_LockMixer()."
---

<p>MIX_UnlockMixer – Unlock a mixer previously locked by a call to <b>MIX_LockMixer</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
void MIX_UnlockMixer(MIX_Mixer *mixer);</code></pre><h2>DESCRIPTION</h2>
<p>While locked, the mixer will not be able to mix more audio or change its internal state another thread. Those other threads will block until the mixer is unlocked again.</p>
<p>Under the hood, this function calls SDL_LockMutex(), so all the same rules apply: the lock can be recursive, it must be unlocked the same number of times from the same thread that locked it, etc.</p>
<p>Unlocking a NULL mixer is a safe no-op.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer to unlock. May be NULL.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This call must be paired with a previous <b>MIX_LockMixer</b> call on the same thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_LockMixer</b>(3)</p>
