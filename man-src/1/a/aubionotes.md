---
title: "aubionotes(1)"
name: "aubionotes"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aubionotes/"
description: "aubionotes – a command line tool to extract musical notes"
---

<p><b>aubionotes </b>- a command line tool to extract musical notes <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>aubionotes source
aubionotes [[-i] source]
           [-r rate] [-B win] [-H hop]
           [-O method] [-t thres] [-d drop]
           [-p method] [-u unit] [-l thres]
           [-T time-format]
           [-s sil]
           [-j] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>aubionotes</b> attempts to detect notes by looking for note onsets and pitches. Consecutive events are segmented using onset detection, while a fundamental frequency extraction algorithm determines their pitch.</p>
<p>When started with an input <i>source</i> (<b>-i</b>/<b>--input</b>), the detected notes are printed on standard output, in seconds and midi note number.</p>
<p>When started without an input <i>source</i>, or with the jack option (<b>-j</b>/<b>--jack</b>), <b>aubionotes</b> starts in jack mode.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (--). A summary of options is included below.</p>
<dl> 
<dt><b><b>-i</b>, <b>--input</b> <i>source</i></b></dt> 
<dd>Run analysis on this audio file. Most uncompressed and compressed are supported, depending on how aubio was built.</dd> 
<dt><b><b>-r</b>, <b>--samplerate</b> <i>rate</i></b></dt> 
<dd>Fetch the input <i>source</i>, resampled at the given sampling <i>rate</i>. The <i>rate</i> should be specified in Hertz as an integer. If 0, the sampling <i>rate</i> of the original <i>source</i> will be used. Defaults to 0.</dd> 
<dt><b><b>-B</b>, <b>--bufsize</b> <i>win</i></b></dt> 
<dd>The size of the buffer to analyze, that is the length of the window used for spectral and temporal computations. Defaults to 512.</dd> 
<dt><b><b>-H</b>, <b>--hopsize</b> <i>hop</i></b></dt> 
<dd>The number of samples between two consecutive analysis. Defaults to 256.</dd> 
<dt><b><b>-O</b>, <b>--onset</b> <i>method</i></b></dt> 
<dd>The onset detection <i>method</i> to use. See ONSET METHODS below. Defaults to 'default'.</dd> 
<dt><b><b>-t</b>, <b>--onset-threshold</b> <i>thres</i></b></dt> 
<dd>Set the threshold value for the onset peak picking. Typical values are typically within 0.001 and 0.900. Defaults to 0.1. Lower threshold values imply more onsets detected. Try 0.5 in case of over-detections. Defaults to 0.3.</dd> 
<dt><b><b>-M</b>, <b>--minioi</b> value</b></dt> 
<dd>Set the minimum inter-onset interval, in seconds, the shortest interval between two consecutive notes. Defaults to 0.030</dd> 
<dt><b><b>-p</b>, <b>--pitch</b> <i>method</i></b></dt> 
<dd>The pitch detection <i>method</i> to use. See PITCH METHODS below. Defaults to 'default'.</dd> 
<dt><b><b>-u</b>, <b>--pitch</b>-<i>unit</i> <i>unit</i></b></dt> 
<dd>The <i>unit</i> to be used to print frequencies. Possible values include midi, bin, cent, and Hz. Defaults to 'Hz'.</dd> 
<dt><b><b>-l</b>, <b>--pitch-tolerance</b> <i>thres</i></b></dt> 
<dd>Set the tolerance for the pitch detection algorithm. Typical values range between 0.2 and 0.9. Pitch candidates found with a confidence less than this threshold will not be selected. The higher the threshold, the more confidence in the candidates. Defaults to unset.</dd> 
<dt><b><b>-s</b>, <b>--silence</b> <i>sil</i></b></dt> 
<dd>Set the silence threshold, in dB, under which the pitch will not be detected. A value of <b>-20.0</b> would eliminate most onsets but the loudest ones. A value of <b>-90.0</b> would select all onsets. Defaults to <b>-90.0</b>.</dd> 
<dt><b><b>-d</b>, <b>--release</b>-<i>drop</i></b></dt> 
<dd>Set the release <i>drop</i> threshold, in dB. If the level drops more than this amount since the last note started, the note will be turned off. Defaults to 10.</dd> 
<dt><b><b>-T</b>, <b>--timeformat</b> format</b></dt> 
<dd>Set time format (samples, ms, seconds). Defaults to seconds.</dd> 
<dt><b><b>-j</b>, <b>--jack</b></b></dt> 
<dd>Use Jack input/output. You will need a Jack connection controller to feed aubio some signal and listen to its output.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print a short help message and exit.</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Be verbose.</dd>
</dl> <h2>ONSET METHODS</h2>
<p>Available methods: default, energy, hfc, complex, phase, specdiff, kl, mkl, specflux.</p>
<p>See <b>aubioonset</b>(1) for details about these methods.</p> <h2>PITCH METHODS</h2>
<p>Available methods: default, schmitt, fcomb, mcomb, specacf, yin, yinfft, yinfast.</p>
<p>See <b>aubiopitch</b>(1) for details about these methods.</p> <h2>SEE ALSO</h2>
<p><b>aubioonset</b>(1), <b>aubiopitch</b>(1), <b>aubiotrack</b>(1), <b>aubioquiet</b>(1), <b>aubiomfcc</b>(1), and <b>aubiocut</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Paul Brossier &lt;piem@aubio.org&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
