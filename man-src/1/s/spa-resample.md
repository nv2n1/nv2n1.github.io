---
title: "spa-resample(1)"
name: "spa-resample"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spa-resample/"
description: "spa-resample – The PipeWire resampler debugging utility"
---

<p>spa-resample – The PipeWire resampler debugging utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>spa-resample [OPTIONS] INFILE OUTFILE</code></pre><h2>DESCRIPTION</h2>
<p>Use the PipeWire resampler to resample input file to output file, following the given options.</p>

<p>This is useful only for testing the resampler.</p>
 <h2>OPTIONS</h2>
<p><b>-r RATE | --rate=RATE</b></p>
<p>Output sample rate.</p>
<p><b>-f FORMAT | --format=FORMAT</b></p>
<p>Output sample format (s8 | s16 | s32 | f32 | f64).</p>
<p><b>-q QUALITY | --quality=QUALITY</b></p>
<p>Resampler output quality (0-14).</p>
<p><b>-c FLAGS | --cpuflags=FLAGS</b></p>
<p>See <b>spa/support/cpu.h</b>.</p>
<p><b>-h</b></p>
<p>Show help.</p>
<p><b>-v</b></p>
<p>Verbose operation.</p> <h2>EXAMPLES</h2>
<p><b>spa-resample</b> -r 48000 -f s32 in.wav out.wav</p>
 <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b></p>
