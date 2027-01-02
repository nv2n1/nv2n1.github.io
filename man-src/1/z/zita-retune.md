---
title: "zita-retune(1)"
name: "zita-retune"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zita-retune/"
description: "zretune – resample an audio file in order to change its pitch"
---

<p>zretune – resample an audio file in order to change its pitch</p> <h2>SYNOPSIS</h2>
<pre><code>zretune [options] input-file output-file</code></pre><h2>DESCRIPTION</h2>
<p><b>zretune</b> resamples an audio file by a the inverse of a ratio given directly or expressed in cents, without changing the nominal sample rate. The result is to change the musical pitch and length of the file. Input can be any audio file readable by the libsndfile library. The output file type is either WAV, WAVEX, CAF, AIFF or FLAC.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display a short help text.</dd> 
<dt><b>--ratio pitch ratio</b></dt> 
<dd>The accepted range is 0.5 to 2.0. The useful range in practice will be smaller.</dd> 
<dt><b>--cent pitch change in cents</b></dt> 
<dd>The number of cents by which the pitch is changed. The accepted range is +/- 1200 cents, the useful range in practice will be something like +/- 100 cents.</dd>
</dl> <h3>Output file type</h3>
<dl> 
<dt><b>--wav</b></dt> 
<dd>Produce a WAV file, or for more than 2 channels, a WAVEX file. This is the default.</dd> 
<dt><b>--amb</b></dt> 
<dd>Produce a WAVEX file with the Ambisonic GUID. Such files should have the <b>.amb</b> filename extension.</dd> 
<dt><b>--caf</b></dt> 
<dd>Produce a Core Audio file.</dd> 
<dt><b>--aiff</b></dt> 
<dd>Produce an AIFF file.</dd> 
<dt><b>--flac</b></dt> 
<dd>Produce a FLAC file.</dd>
</dl> <h3>Output sample format</h3>
<dl> 
<dt><b>--16bit</b></dt> 
<dd>Output sample format is signed 16-bit. This option also enables the use of dithering, described below.</dd> 
<dt><b>--24bit</b></dt> 
<dd>Output sample format is 24-bit. This is the default.</dd> 
<dt><b>--float</b></dt> 
<dd>Output sample format is 32-bit floating point.</dd>
</dl> <h3>Dithering</h3>
<dl> 
<dt><b>--rec</b></dt> 
<dd>Add white dithering noise with a rectangular distribution. This is the best option if the output data is going to processed again, but in that case it would be advisable to use 24-bit or float.</dd> 
<dt><b>--tri</b></dt> 
<dd>Add filtered noise with a triangular distribution. Compared to the rectangular dither this reduces the noise density in the lower frequency range.</dd> 
<dt><b>--lips</b></dt> 
<dd>This uses the optimal error feedback filter described by Stanley Lipschitz. This is recommended is the output is the final distribution format, e.g. for a CD.</dd>
</dl> <h3>Timing</h3>
<dl> 
<dt><b>--pad</b></dt> 
<dd>Insert zero valued input samples at the start and end so that the output includes the full symmetric filter response even for the first and last samples.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Zero in case there are no errors, non-zero otherwise.</p> <h2>AUTHOR</h2>
<p>Fons Adriaensen (fons (at) linuxaudio.org)</p>
