---
title: "SDL::AudioCVT(3)"
name: "sdl-audiocvt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-audiocvt/"
description: "SDL::AudioCVT – Audio Conversion Structure"
---

<p>SDL::AudioCVT -- Audio Conversion Structure</p> <h2>CATEGORY</h2>
<p>Core, Audio, Structure</p>  <h2>DESCRIPTION</h2>
<p>The &quot;SDL::AudioCVT&quot; is used to convert audio data between different formats. A &quot;SDL::AudioCVT&quot; structure is created with the &quot;SDL::AudioCVT-&quot;build&gt; function, while the actual conversion is done by the &quot;SDL::Audio::convert_audio&quot; function.</p> <h2>METHODS</h2> <h3>new</h3>
<p>This constructor returns an empty &quot;SDL::AudioCVT&quot; structure.</p> <h3>build</h3>
<pre> $cvt = SDL::AudioCVT-&gt;build( $src_format, $src_channels, $src_rate
                              $dst_format, $dst_channels, $dst_rate );
</pre>
<p>Before an &quot;SDL::AudioCVT&quot; structure can be used to convert audio data it must be initialized with source and destination information.</p>
<p>&quot;src_format&quot; and &quot;dst_format&quot; are the source and destination format of the conversion. (For information on audio formats see &quot;SDL::AudioSpec&quot;). &quot;src_channels&quot; and &quot;dst_channels&quot; are the number of channels in the source and destination formats. Finally, &quot;src_rate&quot; and &quot;dst_rate&quot; are the frequency or samples-per-second of the source and destination formats. Once again, see &quot;SDL::AudioSpec&quot;.</p>
<p>Currently (SDL-1.2.11) only rate conversions of 2x and (1/2)x with x &gt; 0 are done, nearing the requested rate conversion.</p>
<p>See &quot;SDL::Audio::convert_audio&quot;.</p> <h3>needed</h3>
<p>Set to one if the conversion is possible</p> <h3>src_format</h3>
<p>Audio format of the source</p> <h3>dest_format</h3>
<p>Audio format of the destination</p> <h3>rate_incr</h3>
<p>Rate conversion increment</p> <h3>len</h3>
<p>Length of the original audio buffer in bytes</p> <h3>len_cvt</h3>
<p>Length of converted audio buffer in bytes (calculated)</p> <h3>len_mult</h3>
<p>&quot;buf&quot; must be &quot;len*len_mult&quot; bytes in size (calculated)</p> <h3>len_ratio</h3>
<p>Final audio size is &quot;len*len_ratio&quot;</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
