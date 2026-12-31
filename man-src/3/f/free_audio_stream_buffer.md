---

title: "free_audio_stream_buffer(3)"
name: "free_audio_stream_buffer"
section: "3"
letter: "f"
url: "/docs/linux/man/3-free_audio_stream_buffer/"
description: "free_audio_stream_buffer – Tells the audio stream player new data can be played. Allegro game programming library."
---

<p>free_audio_stream_buffer – Tells the audio stream player new data can be played. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void free_audio_stream_buffer(AUDIOSTREAM *stream);</code></pre><h2>DESCRIPTION</h2>
<p>Call this function after get_audio_stream_buffer() returns a non-NULL address, to indicate that you have loaded a new block of samples to that location and the data is now ready to be played. Example:</p>

<pre>   mem_chunk = get_audio_stream_buffer(buffer);
   if (mem_chunk != NULL) {
      /* Refill the stream buffer. */
      ...
      free_audio_stream_buffer(buffer);
   }</pre>

 <h2>SEE ALSO</h2>
<p><b>get_audio_stream_buffer</b>(3alleg4), <b>exstream</b>(3alleg4)</p>
