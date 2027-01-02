---
title: "sndfile-resample(1)"
name: "sndfile-resample"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndfile-resample/"
description: "sndfile-resample – sample rate converter"
---

<p><code>sndfile-resample</code> – sample rate converter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sndfile-resample</code></td> <td>[<code>-c</code> <var>number</var>] <code>-to</code> <var>rate</var> <var>input</var> <var>output</var></td> </tr>
</table><table> <tr> <td><code>sndfile-resample</code></td> <td>[<code>-c</code> <var>number</var>] <code>-by</code> <var>ratio</var> <var>input</var> <var>output</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sndfile-resample</code> is a sample rate converter using libsndfile for file I/O and Secret Rabbit Code (aka libsamplerate) for performing the conversion. It works on any file format supported by libsndfile with any number of channels (limited only by host memory).</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code> <var>number</var></dt> 
<dd>Choose the converter type from the following list: <dl> 
<dt>0</dt> 
<dd>Best Sinc Interpolator</dd> 
<dt>1</dt> 
<dd>Medium Sinc Interpolator (default)</dd> 
<dt>2</dt> 
<dd>Fastest Sinc Interpolator</dd> 
<dt>3</dt> 
<dd>ZOH Interpolator</dd> 
<dt>4</dt> 
<dd>Linear Interpolator</dd> </dl> </dd> 
<dt><code>-to</code> <var>rate</var></dt> 
<dd>Convert to the specified sample <var>rate</var>.</dd> 
<dt><code>-by</code> <var>ratio</var></dt> 
<dd>Change the sample rate by the given <var>ratio</var>, which can be any positive real; the resulting rate is floored to an integer. For instance, changing the rate of 44100 by a factor of 1.3333 results in a sample rate of 58798.</dd> 
<dt><code>--no-normalize</code></dt> 
<dd>Disable clipping check and normalization.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="http://www.mega-nerd.com/libsndfile/">http://www.mega-nerd.com/libsndfile/</a> <a href="http://www.mega-nerd.com/libsamplerate/">http://www.mega-nerd.com/libsamplerate/</a></p> <h2>AUTHORS</h2>
<p>Erik de Castro Lopo &lt;<a href="mailto:erikd@mega-nerd.com">erikd@mega-nerd.com</a>&gt;</p>
