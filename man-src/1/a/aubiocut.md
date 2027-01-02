---
title: "aubiocut(1)"
name: "aubiocut"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aubiocut/"
description: "aubiocut – a command line tool to slice sound files at onset or beat timestamps"
---

<p><b>aubiocut </b>- a command line tool to slice sound files at onset or beat timestamps <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>aubiocut source
aubiocut [[-i] source]
         [-r rate] [-B win] [-H hop]
         [-O method] [-t thres]
         [-b] [-c]
         [-v] [-q] [-h]</code></pre><h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (--). A summary of options is included below.</p>
<dl> 
<dt><b><b>-i</b>, <b>--input</b> <i>source</i></b></dt> 
<dd>Run analysis on this audio file. Most uncompressed and compressed are supported, depending on how aubio was built.</dd> 
<dt><b><b>-r</b>, <b>--samplerate</b> <i>rate</i></b></dt> 
<dd>Fetch the input <i>source</i>, resampled at the given sampling <i>rate</i>. The <i>rate</i> should be specified in Hertz as an integer. If set to 0, the sampling <i>rate</i> of the original <i>source</i> will be used. Defaults to 0.</dd> 
<dt><b><b>-B</b>, <b>--bufsize</b> <i>win</i></b></dt> 
<dd>The size of the buffer to analyze, that is the length of the window used for spectral and temporal computations. Defaults to 512.</dd> 
<dt><b><b>-H</b>, <b>--hopsize</b> <i>hop</i></b></dt> 
<dd>The number of samples between two consecutive analysis. Defaults to 256.</dd> 
<dt><b><b>-O</b>, <b>--onset</b> <i>method</i></b></dt> 
<dd>The onset detection <i>method</i> to use. See ONSET METHODS below. Defaults to 'default'.</dd> 
<dt><b><b>-b</b>, <b>--beat</b></b></dt> 
<dd>Use beat locations instead of onset locations.</dd> 
<dt><b><b>-t</b>, <b>--onset-threshold</b> <i>thres</i></b></dt> 
<dd>Set the threshold value for the onset peak picking. Values are typically in the range [0.001, 0.900]. Lower threshold values imply more onsets detected. Increasing this threshold should reduce the number of incorrect detections. Defaults to 0.3.</dd> 
<dt><b><b>-c</b>, <b>--cut</b></b></dt> 
<dd>Cut input sound file at detected labels. A new sound files for each slice will be created in the current directory.</dd> 
<dt><b><b>-o</b>, <b>--output</b> directory</b></dt> 
<dd>Specify the directory path where slices of the original <i>source</i> should be created.</dd> 
<dt><b><b>--cut-until-nsamples</b> n</b></dt> 
<dd>How many extra samples should be added at the end of each slice (default 0).</dd> 
<dt><b><b>--cut-until-nslices</b> n</b></dt> 
<dd>How many extra slices should be added at the end of each slice (default 0).</dd> 
<dt><b><b>--create-first</b></b></dt> 
<dd>Alway create first slice.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print a short help message and exit.</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Be verbose.</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Be quiet.</dd>
</dl> <h2>ONSET METHODS</h2>
<p>Available methods: default, energy, hfc, complex, phase, specdiff, kl, mkl, specflux.</p>
<p>See <b>aubioonset</b>(1) for details about these methods.</p> <h2>SEE ALSO</h2>
<p><b>aubioonset</b>(1), <b>aubiopitch</b>(1), <b>aubiotrack</b>(1), <b>aubionotes</b>(1), <b>aubioquiet</b>(1), and <b>aubiomfcc</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Paul Brossier &lt;piem@aubio.org&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
