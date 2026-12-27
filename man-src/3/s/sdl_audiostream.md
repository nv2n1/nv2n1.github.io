---
title: "SDL_AudioStream(3)"
name: "sdl_audiostream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audiostream/"
description: "SDL_AudioStream – The opaque handle that represents an audio stream."
---

<p>SDL_AudioStream – The opaque handle that represents an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
typedef struct SDL_AudioStream SDL_AudioStream;</code></pre><h2>DESCRIPTION</h2>
<p><b>SDL_AudioStream</b> is an audio conversion interface.</p>
<p>• It can handle resampling data in chunks without generating artifacts, when it doesn't have the complete buffer available.</p>
<p>• It can handle incoming data in any variable size.</p>
<p>• It can handle input/output format changes on the fly.</p>
<p>• It can remap audio channels between inputs and outputs.</p>
<p>• You push data as you have it, and pull it when you need it; the stream will buffer data as needed.</p>
<p>• It can also function as a basic audio data queue even if you just have sound that needs to pass from one place to another.</p>
<p>• You can hook callbacks up to them when more data is added or requested, to manage data on-the-fly.</p>
<p>Audio streams are the core of the SDL3 audio interface. You create one or more of them, bind them to an opened audio device, and feed data to them (or for recording, consume data from them).</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateAudioStream</b>(3)</p>
