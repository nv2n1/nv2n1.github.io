---
title: "zita-resampler(1)"
name: "zita-resampler"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zita-resampler/"
description: "zresample – resample and change sample format of audio files"
---

<p>zresample – resample and change sample format of audio files</p> <h2>SYNOPSIS</h2>
<pre><code>zresample [options] input-file output-file</code></pre><h2>DESCRIPTION</h2>
<p><b>zresample</b> copies an audio file, changing the sample rate and/or the sample format. For 16-bit output it can also dither the audio signal. Input can be any audio file readable by the libsndfile library. The output file type is either WAV, WAVEX, CAF, AIFF or FLAC.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display a short help text.</dd> 
<dt><b>--rate sample-rate</b></dt> 
<dd>Set the output sample rate. <b>Zresample</b> uses the zita-resampler library which means that not all combinations of input/output sample rate will be accepted. The resample ratio must be a reducable to a fraction <b>a/b</b> with both <b>a</b> and <b>b</b> less than or equal to 1000.</dd> 
<dt><b>--gain gain</b></dt> 
<dd>Gain in dB, default zero.</dd>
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
