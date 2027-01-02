---
title: "mkss(1)"
name: "mkss"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkss/"
description: "mkss – calculate average spectrum for spectral subtraction"
---

<p><br/> mkss</p> <h2>NAME</h2><p> mkss <br/> - calculate average spectrum for spectral subtraction</p> <h2>SYNOPSIS</h2>
<pre><code>mkss [options...] {filename}</code></pre><h2>DESCRIPTION</h2>
<p><b>mkss</b> is a tool to estimate noise spectrum for spectral subtraction on Julius. It reads a few seconds of sound data from microphone input, calculate the average spectrum and save it to a file. The output file can be used as a noise spectrum data in Julius (option &quot;<b>-ssload</b>&quot;).</p>
<p>The recording will start immediately after startup. Sampling format is 16bit, monoral. If outpue file already exist, it will be overridden.</p> <h2>OPTIONS</h2>
<p><b> -freq </b> <i>Hz</i></p>
<p>Sampling frequency in Hz (default: 16,000)</p>
<p><b> -len </b> <i>msec</i></p>
<p>capture length in milliseconds (default: 3000)</p>
<p><b> -fsize </b> <i>sample_num</i></p>
<p>frame size in number of samples (default: 400)</p>
<p><b> -fshift </b> <i>sample_num</i></p>
<p>frame shift in number of samples (default: 160)</p> <h2>SEE ALSO</h2>
<p><b> julius </b>( 1 )</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 Information-technology Promotion Agency, Japan</p>
<p>Copyright (c) 1991-2008 Kawahara Lab., Kyoto University</p>
<p>Copyright (c) 2000-2005 Shikano Lab., Nara Institute of Science and Technology</p>
<p>Copyright (c) 2005-2008 Julius project team, Nagoya Institute of Technology</p> <h2>LICENSE</h2>
<p>The same as Julius.</p>
