---
title: "aubiotrack(1)"
name: "aubiotrack"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aubiotrack/"
description: "aubiotrack – a command line tool to extract musical beats from audio signals"
---

<p><b>aubiotrack </b>- a command line tool to extract musical beats from audio signals <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>aubiotrack source
aubiotrack [[-i] source] [-o sink]
           [-r rate] [-B win] [-H hop]
           [-T time-format]
           [-s sil] [-m]
           [-j] [-N miditap-note] [-V miditap-velo]
           [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>aubiotrack</b> attempts to detect beats, the time where one would intuitively be tapping his foot.</p>
<p>When started with an input <i>source</i> (<b>-i</b>/<b>--input</b>), the detected beats are given on the console, in seconds.</p>
<p>When started without an input <i>source</i>, or with the jack option (<b>-j</b>/<b>--jack</b>), <b>aubiotrack</b> starts in jack mode.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (--). A summary of options is included below.</p>
<dl> 
<dt><b><b>-i</b>, <b>--input</b> <i>source</i></b></dt> 
<dd>Run analysis on this audio file. Most uncompressed and compressed are supported, depending on how aubio was built.</dd> 
<dt><b><b>-o</b>, <b>--output</b> <i>sink</i></b></dt> 
<dd>Save results in this file. The file will be created on the model of the input file. Beats are marked by a short wood-block like sound.</dd> 
<dt><b><b>-r</b>, <b>--samplerate</b> <i>rate</i></b></dt> 
<dd>Fetch the input <i>source</i>, resampled at the given sampling <i>rate</i>. The <i>rate</i> should be specified in Hertz as an integer. If 0, the sampling <i>rate</i> of the original <i>source</i> will be used. Defaults to 0.</dd> 
<dt><b><b>-B</b>, <b>--bufsize</b> <i>win</i></b></dt> 
<dd>The size of the buffer to analyze, that is the length of the window used for spectral and temporal computations. Defaults to 512.</dd> 
<dt><b><b>-H</b>, <b>--hopsize</b> <i>hop</i></b></dt> 
<dd>The number of samples between two consecutive analysis. Defaults to 256.</dd> 
<dt><b><b>-s</b>, <b>--silence</b> <i>sil</i></b></dt> 
<dd>Set the silence threshold, in dB, under which the pitch will not be detected. A value of <b>-20.0</b> would eliminate most onsets but the loudest ones. A value of <b>-90.0</b> would select all onsets. Defaults to <b>-90.0</b>.</dd> 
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
<dt><b><b>-T</b>, <b>--timeformat</b> format</b></dt> 
<dd>Set time format (samples, ms, seconds). Defaults to seconds.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print a short help message and exit.</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Be verbose.</dd>
</dl> <h2>BEAT TRACKING METHODS</h2>
<p>Aubio currently implements one the causal beat tracking algorithm designed by Matthew Davies and described in the following articles:</p>
<p>Matthew E. P. Davies and Mark D. Plumbley. Causal tempo tracking of audio. In Proceedings of the International Symposium on Music Information Retrieval (ISMIR), pages 164­169, Barcelona, Spain, 2004.</p>
<p>Matthew E. P. Davies, Paul Brossier, and Mark D. Plumbley. Beat tracking towards automatic musical accompaniment. In Proceedings of the Audio Engineering Society 118th Convention, Barcelona, Spain, May 2005.</p> <h2>SEE ALSO</h2>
<p><b>aubioonset</b>(1), <b>aubiopitch</b>(1), <b>aubionotes</b>(1), <b>aubioquiet</b>(1), <b>aubiomfcc</b>(1), and <b>aubiocut</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Paul Brossier &lt;piem@aubio.org&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
