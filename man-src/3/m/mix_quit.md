---
title: "MIX_Quit(3)"
name: "mix_quit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_quit/"
description: "MIX_Quit – Deinitialize the SDL_mixer library."
---

<p>MIX_Quit – Deinitialize the SDL_mixer library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
void MIX_Quit(void);</code></pre><h2>DESCRIPTION</h2>
<p>This must be called when done with the library, probably at the end of your program.</p>
<p>It is safe to call this multiple times; the library will only deinitialize once, when this function is called the same number of times as <b>MIX_Init</b> was successfully called.</p>
<p>Once you have successfully deinitialized the library, it is safe to call <b>MIX_Init</b> to reinitialize it for further use.</p>
<p>On successful deinitialization, SDL_mixer will destroy almost all created objects, including objects of type:</p>
<p>• <b>MIX_Mixer</b></p>
<p>• <b>MIX_Track</b></p>
<p>• <b>MIX_Audio</b></p>
<p>• <b>MIX_Group</b></p>
<p>• <b>MIX_AudioDecoder</b></p>
<p>...which is to say: it's possible a single call to this function will clean up anything it allocated, stop all audio output, close audio devices, etc. Don't attempt to destroy objects after this call. The app is still encouraged to manage their resources carefully and clean up first, treating this function as a safety net against memory leaks.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_Init</b>(3)</p>
