---
title: "aubioonset(1)"
name: "aubioonset"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aubioonset/"
description: "aubioonset – a command line tool to extract musical onset times"
---

<p><b>aubioonset </b>- a command line tool to extract musical onset times <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>aubioonset source
aubioonset [[-i] source] [-o sink]
           [-r rate] [-B win] [-H hop]
           [-O method] [-t thres]
           [-T time-format]
           [-s sil] [-m] [-f]
           [-j] [-N miditap-note] [-V miditap-velo]
           [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>aubioonset</b> attempts to detect onset times, the beginning of discrete sound events, in audio signals.</p>
<p>When started with an input <i>source</i> (<b>-i</b>/<b>--input</b>), the detected onset times are given on the console, in seconds.</p>
<p>When started without an input <i>source</i>, or with the jack option (<b>-j</b>/<b>--jack</b>), <b>aubioonset</b> starts in jack mode.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (--). A summary of options is included below.</p>
<dl> 
<dt><b><b>-i</b>, <b>--input</b> <i>source</i></b></dt> 
<dd>Run analysis on this audio file. Most uncompressed and compressed are supported, depending on how aubio was built.</dd> 
<dt><b><b>-o</b>, <b>--output</b> <i>sink</i></b></dt> 
<dd>Save results in this file. The file will be created on the model of the input file. Onset times are marked by a short wood-block like sound.</dd> 
<dt><b><b>-r</b>, <b>--samplerate</b> <i>rate</i></b></dt> 
<dd>Fetch the input <i>source</i>, resampled at the given sampling <i>rate</i>. The <i>rate</i> should be specified in Hertz as an integer. If 0, the sampling <i>rate</i> of the original <i>source</i> will be used. Defaults to 0.</dd> 
<dt><b><b>-B</b>, <b>--bufsize</b> <i>win</i></b></dt> 
<dd>The size of the buffer to analyze, that is the length of the window used for spectral and temporal computations. Defaults to 512.</dd> 
<dt><b><b>-H</b>, <b>--hopsize</b> <i>hop</i></b></dt> 
<dd>The number of samples between two consecutive analysis. Defaults to 256.</dd> 
<dt><b><b>-O</b>, <b>--onset</b> <i>method</i></b></dt> 
<dd>The onset detection <i>method</i> to use. See ONSET METHODS below. Defaults to 'default'.</dd> 
<dt><b><b>-t</b>, <b>--onset-threshold</b> <i>thres</i></b></dt> 
<dd>Set the threshold value for the onset peak picking. Values are typically in the range [0.001, 0.900]. Lower threshold values imply more onsets detected. Increasing this threshold should reduce the number of incorrect detections. Defaults to 0.3.</dd> 
<dt><b><b>-M</b>, <b>--minioi</b> value</b></dt> 
<dd>Set the minimum inter-onset interval, in seconds, the shortest interval between two consecutive onsets. Defaults to 0.020</dd> 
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
<dt><b><b>-N</b>, --<i>miditap-note</i></b></dt> 
<dd>Override note value for MIDI tap. Defaults to 69.</dd> 
<dt><b><b>-V</b>, <b>--miditap-velop</b></b></dt> 
<dd>Override velocity value for MIDI tap. Defaults to 65.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print a short help message and exit.</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Be verbose.</dd>
</dl> <h2>ONSET METHODS</h2>
<p>Available methods are:</p>
<dl> 
<dt><b>default</b></dt> 
<dd>Default distance, currently hfc</dd>
</dl>
<p>Default: 'default' (currently set to hfc)</p>
<dl> 
<dt><b>energy</b></dt> 
<dd>Energy based distance</dd>
</dl>
<p>This function calculates the local energy of the input spectral frame.</p>
<dl> 
<dt><b>hfc</b></dt> 
<dd>High-Frequency content</dd>
</dl>
<p>This <i>method</i> computes the High Frequency Content (HFC) of the input spectral frame. The resulting function is efficient at detecting percussive onsets.</p>
<p>Paul Masri. Computer modeling of Sound for Transformation and Synthesis of Musical Signal. PhD dissertation, University of Bristol, UK, 1996.</p>
<dl> 
<dt><b>complex</b></dt> 
<dd>Complex domain onset detection function</dd>
</dl>
<p>This function uses information both in frequency and in phase to determine changes in the spectral content that might correspond to musical onsets. It is best suited for complex signals such as polyphonic recordings.</p>
<dl> 
<dt><b>Christopher Duxbury, Mike E. Davies, and Mark B. Sandler.</b></dt> 
<dd>Complex domain onset detection for musical signals. In Proceedings of the Digital Audio Effects Conference, DAFx-03, pages 90-93, London, UK, 2003.</dd> 
<dt><b>phase</b></dt> 
<dd>Phase based onset detection function</dd>
</dl>
<p>This function uses information both in frequency and in phase to determine changes in the spectral content that might correspond to musical onsets. It is best suited for complex signals such as polyphonic recordings.</p>
<dl> 
<dt><b>Juan-Pablo Bello, Mike P. Davies, and Mark B. Sandler.</b></dt> 
<dd>Phase-based note onset detection for music signals. In Proceedings of the IEEE International Conference on Acoustics Speech and Signal Processing, pages 441­444, Hong-Kong, 2003.</dd> 
<dt><b>specdiff</b></dt> 
<dd>Spectral difference onset detection function</dd>
</dl>
<p>Jonhatan Foote and Shingo Uchihashi. The beat spectrum: a new approach to rhythm analysis. In IEEE International Conference on Multimedia and Expo (ICME 2001), pages 881­884, Tokyo, Japan, August 2001.</p>
<dl> 
<dt><b>kl</b></dt> 
<dd>Kulback-Liebler onset detection function</dd>
</dl>
<p>Stephen Hainsworth and Malcom Macleod. Onset detection in music audio signals. In Proceedings of the International Computer Music Conference (ICMC), Singapore, 2003.</p>
<dl> 
<dt><b>mkl</b></dt> 
<dd>Modified Kulback-Liebler onset detection function</dd>
</dl>
<p>Paul Brossier, ``Automatic annotation of musical audio for interactive systems'', Chapter 2, Temporal segmentation, PhD thesis, Centre for Digital music, Queen Mary University of London, London, UK, 2006.</p>
<dl> 
<dt><b>specflux</b></dt> 
<dd>Spectral flux</dd>
</dl>
<p>Simon Dixon, Onset Detection Revisited, in ``Proceedings of the 9th International Conference on Digital Audio Effects'' (DAFx-06), Montreal, Canada, 2006.</p> <h2>SEE ALSO</h2>
<p><b>aubiopitch</b>(1), <b>aubiotrack</b>(1), <b>aubionotes</b>(1), <b>aubioquiet</b>(1), <b>aubiomfcc</b>(1), and <b>aubiocut</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Paul Brossier &lt;piem@aubio.org&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
