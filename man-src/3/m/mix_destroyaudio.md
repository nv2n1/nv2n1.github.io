---
title: "MIX_DestroyAudio(3)"
name: "mix_destroyaudio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_destroyaudio/"
description: "MIX_DestroyAudio – Destroy the specified audio."
---

<p>MIX_DestroyAudio – Destroy the specified audio.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
void MIX_DestroyAudio(MIX_Audio *audio);</code></pre><h2>DESCRIPTION</h2>
<p><b>MIX_Audio</b> is reference-counted internally, so this function only unrefs it. If doing so causes the reference count to drop to zero, the <b>MIX_Audio</b> will be deallocated. This allows the system to safely operate if the audio is still assigned to a <b>MIX_Track</b> at the time of destruction. The actual destroying will happen when the track stops using it.</p>
<p>But from the caller's perspective, once this function is called, it should assume the <b>audio</b> pointer has become invalid.</p>
<p>Destroying a NULL <b>MIX_Audio</b> is a legal no-op.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>audio</i></dt> 
<dd>the audio to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
