---
title: "aubiopitch(1)"
name: "aubiopitch"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aubiopitch/"
description: "aubiopitch – a command line tool to extract musical pitch"
---

<p><b>aubiopitch </b>- a command line tool to extract musical pitch <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>aubiopitch source
aubiopitch [[-i] source] [-o sink]
           [-r rate] [-B win] [-H hop]
           [-p method] [-u unit] [-l thres]
           [-T time-format]
           [-s sil] [-f]
           [-v] [-h] [-j]</code></pre><h2>DESCRIPTION</h2>
<p><b>aubiopitch</b> attempts to detect the pitch, the perceived height of a musical note.</p>
<p>When started with an input <i>source</i> (<b>-i</b>/<b>--input</b>), the detected pitch are printed on the console, prefixed by a timestamp in seconds. If no pitch candidate is found, the output is 0.</p>
<p>When started without an input <i>source</i>, or with the jack option (<b>-j</b>/<b>--jack</b>), <b>aubiopitch</b> starts in jack mode.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (--). A summary of options is included below.</p>
<dl> 
<dt><b><b>-i</b>, <b>--input</b> <i>source</i></b></dt> 
<dd>Run analysis on this audio file. Most uncompressed and compressed are supported, depending on how aubio was built.</dd> 
<dt><b><b>-o</b>, <b>--output</b> <i>sink</i></b></dt> 
<dd>Save results in this file. The file will be created on the model of the input file. The detected frequency is played at the detected loudness.</dd> 
<dt><b><b>-r</b>, <b>--samplerate</b> <i>rate</i></b></dt> 
<dd>Fetch the input <i>source</i>, resampled at the given sampling <i>rate</i>. The <i>rate</i> should be specified in Hertz as an integer. If 0, the sampling <i>rate</i> of the original <i>source</i> will be used. Defaults to 0.</dd> 
<dt><b><b>-B</b>, <b>--bufsize</b> <i>win</i></b></dt> 
<dd>The size of the buffer to analyze, that is the length of the window used for spectral and temporal computations. Defaults to 2048.</dd> 
<dt><b><b>-H</b>, <b>--hopsize</b> <i>hop</i></b></dt> 
<dd>The number of samples between two consecutive analysis. Defaults to 256.</dd> 
<dt><b><b>-p</b>, <b>--pitch</b> <i>method</i></b></dt> 
<dd>The pitch detection <i>method</i> to use. See PITCH METHODS below. Defaults to 'default'.</dd> 
<dt><b><b>-u</b>, <b>--pitch</b>-<i>unit</i> <i>unit</i></b></dt> 
<dd>The <i>unit</i> to be used to print frequencies. Possible values include midi, bin, cent, and Hz. Defaults to 'Hz'.</dd> 
<dt><b><b>-l</b>, <b>--pitch-tolerance</b> <i>thres</i></b></dt> 
<dd>Set the tolerance for the pitch detection algorithm. Typical values range between 0.2 and 0.9. Pitch candidates found with a confidence less than this threshold will not be selected. The higher the threshold, the more confidence in the candidates. Defaults to unset.</dd> 
<dt><b><b>-s</b>, <b>--silence</b> <i>sil</i></b></dt> 
<dd>Set the silence threshold, in dB, under which the onset will not be detected. A value of <b>-20.0</b> would eliminate most onsets but the loudest ones. A value of <b>-90.0</b> would select all onsets. Defaults to <b>-90.0</b>.</dd> 
<dt><b><b>-T</b>, <b>--timeformat</b> format</b></dt> 
<dd>Set time format (samples, ms, seconds). Defaults to seconds.</dd> 
<dt><b><b>-m</b>, <b>--mix-input</b></b></dt> 
<dd>Mix <i>source</i> signal to the output signal before writing to <i>sink</i>.</dd> 
<dt><b><b>-f</b>, <b>--force-overwrite</b></b></dt> 
<dd>Overwrite output file if it already exists.</dd> 
<dt><b><b>-j</b>, <b>--jack</b></b></dt> 
<dd>Use Jack input/output. You will need a Jack connection controller to feed aubio some signal and listen to its output.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print a short help message and exit.</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Be verbose.</dd>
</dl> <h2>PITCH METHODS</h2>
<p>Available methods are:</p>
<dl> 
<dt><b>default</b></dt> 
<dd>use the default <i>method</i></dd>
</dl>
<p>Currently, the default <i>method</i> is set to yinfft.</p>
<dl> 
<dt><b>schmitt</b></dt> 
<dd>Schmitt trigger</dd>
</dl>
<p>This pitch extraction <i>method</i> implements a Schmitt trigger to estimate the period of a signal. It is computationally very inexpensive, but also very sensitive to noise.</p>
<dl> 
<dt><b>fcomb</b></dt> 
<dd>a fast harmonic comb filter</dd>
</dl>
<p>This pitch extraction <i>method</i> implements a fast harmonic comb filter to determine the fundamental frequency of a harmonic sound.</p>
<dl> 
<dt><b>mcomb</b></dt> 
<dd>multiple-comb filter</dd>
</dl>
<p>This fundamental frequency estimation algorithm implements spectral flattening, multi-comb filtering and peak histogramming.</p>
<dl> 
<dt><b>specacf</b></dt> 
<dd>Spectral auto-correlation function</dd> 
<dt><b>yin</b></dt> 
<dd>YIN algorithm</dd>
</dl>
<p>This algorithm was developed by A. de Cheveigne and H. Kawahara and was first published in:</p>
<p>De Cheveigné, A., Kawahara, H. (2002) &quot;YIN, a fundamental frequency estimator for speech and music&quot;, J. Acoust. Soc. Am. 111, 1917-1930.</p>
<dl> 
<dt><b>yinfft</b></dt> 
<dd>Yinfft algorithm</dd>
</dl>
<p>This algorithm was derived from the YIN algorithm. In this implementation, a Fourier transform is used to compute a tapered square difference function, which allows spectral weighting. Because the difference function is tapered, the selection of the period is simplified.</p>
<p>Paul Brossier, Automatic annotation of musical audio for interactive systems, Chapter 3, Pitch Analysis, PhD thesis, Centre for Digital music, Queen Mary University of London, London, UK, 2006.</p>
<dl> 
<dt><b>yinfast</b></dt> 
<dd>YIN algorithm (accelerated)</dd>
</dl>
<p>An optimised implementation of the YIN algorithm, yielding results identical to the original YIN algorithm, while reducing its computational cost from <b>O</b>(n^2) to <b>O</b>(n <b>log</b>(n)).</p> <h2>SEE ALSO</h2>
<p><b>aubioonset</b>(1), <b>aubiotrack</b>(1), <b>aubionotes</b>(1), <b>aubioquiet</b>(1), <b>aubiomfcc</b>(1), and <b>aubiocut</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Paul Brossier &lt;piem@aubio.org&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
