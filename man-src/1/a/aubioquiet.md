---
title: "aubioquiet(1)"
name: "aubioquiet"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aubioquiet/"
description: "aubioquiet – a command line tool to extracts quiet and loud regions from a file"
---

<p><b>aubioquiet </b>- a command line tool to extracts quiet and loud regions from a file <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>aubioquiet source
aubioquiet [[-i] source]
           [-r rate] [-B win] [-H hop]
           [-T time-format]
           [-s sil]
           [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>aubioquiet</b> will print a timestamp each time it detects a new silent region or a new loud region in a sound file.</p>
<p>When started with an input <i>source</i> (<b>-i</b>/<b>--input</b>), the detected timestamps are printed on the console, in seconds.</p> <h2>OPTIONS</h2>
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
<dt><b><b>-s</b>, <b>--silence</b> <i>sil</i></b></dt> 
<dd>Set the silence threshold, in dB, under which the pitch will not be detected. Defaults to <b>-90.0</b>.</dd> 
<dt><b><b>-T</b>, <b>--timeformat</b> format</b></dt> 
<dd>Set time format (samples, ms, seconds). Defaults to seconds.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print a short help message and exit.</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Be verbose.</dd>
</dl> <h2>EXAMPLE OUTPUT</h2>
<p>NOISY: 28.775330</p>
<p>QUIET: 28.914648</p> <h2>SEE ALSO</h2>
<p><b>aubioonset</b>(1), <b>aubiopitch</b>(1), <b>aubiotrack</b>(1), <b>aubionotes</b>(1), <b>aubiomfcc</b>(1), and <b>aubiocut</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Paul Brossier &lt;piem@aubio.org&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 any later version published by the Free Software Foundation.</p>
