---
title: "MIX_LockMixer(3)"
name: "mix_lockmixer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_lockmixer/"
description: "MIX_LockMixer – Lock a mixer by obtaining its internal mutex."
---

<p>MIX_LockMixer – Lock a mixer by obtaining its internal mutex.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
void MIX_LockMixer(MIX_Mixer *mixer);</code></pre><h2>DESCRIPTION</h2>
<p>While locked, the mixer will not be able to mix more audio or change its internal state in another thread. Those other threads will block until the mixer is unlocked again.</p>
<p>Under the hood, this function calls SDL_LockMutex(), so all the same rules apply: the lock can be recursive, it must be unlocked the same number of times from the same thread that locked it, etc.</p>
<p>Just about every SDL_mixer API _also_ locks the mixer while doing its work, as does the SDL audio device thread while actual mixing is in progress, so basic use of this library never requires the app to explicitly lock the device to be thread safe. There are two scenarios where this can be useful, however:</p>
<p>• The app has a provided a callback that the mixing thread might call, and there is some app state that needs to be protected against race conditions as changes are made and mixing progresses simultaneously. Any lock can be used for this, but this is a conveniently-available lock.</p>
<p>• The app wants to make multiple, atomic changes to the mix. For example, to start several tracks at the exact same moment, one would lock the mixer, call <b>MIX_PlayTrack</b> multiple times, and then unlock again; all the tracks will start mixing on the same sample frame.</p>
<p>Each call to this function must be paired with a call to <b>MIX_UnlockMixer</b> from the same thread. It is safe to lock a mixer multiple times; it remains locked until the final matching unlock call.</p>
<p>Do not lock the mixer for significant amounts of time, or it can cause audio dropouts. Just do simple things quickly and unlock again.</p>
<p>Locking a NULL mixer is a safe no-op.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer to lock. May be NULL.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_UnlockMixer</b>(3)</p>
