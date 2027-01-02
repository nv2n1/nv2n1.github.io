---
title: "subp2pgm(1)"
name: "subp2pgm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-subp2pgm/"
description: "subp2pgm – convert VobSub DVD subtitles into pgm files and xml description"
---

<p>subp2pgm – convert VobSub DVD subtitles into pgm files and xml description</p> <h2>SYNOPSIS</h2>
<pre><code>subp2pgm [-hvf] [-o output] [-s sid] vobsub</code></pre><h2>DESCRIPTION</h2>
<p><b>subp2pgm</b> converts DVD subtitles from the VobSub format into an intermediate form suitable for OCR extraction.</p>
<p><b>subp2pgm</b> takes two files as input, which should be named &lt;vobsub&gt;.idx and &lt;vobsub&gt;.sub, where <i>vobsub</i> is the basename of the files.</p>
<p><b>subp2pgm</b> outputs one .pgm graphics file for each subtitle image, and a .xml description file with correct timing annotation, where each subtitle entry is replaced by the corresponding graphics file.</p>
<p>After OCR conversion, such a file can be transformed into a proper srt file by <b>subptools</b>(1). The options are as follows:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage and quit.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase verbosity level.</dd> 
<dt><b>-f, --forced</b></dt> 
<dd>Extract forced subtitles only.</dd> 
<dt><b>-n, --normalize</b></dt> 
<dd>Normalize the palette.</dd> 
<dt><b>-o, --output </b><i>output</i></dt> 
<dd>Basename for all pgm output files and the xml description.</dd> 
<dt><b>-s, --sid </b><i>sid</i></dt> 
<dd>Selects subtitle id from a vobsub file with several subtitle streams. Defaults to 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>subptools</b>(1)</p> <h2>AUTHORS</h2>
<p>Manual page by Marc Espie, Olivier Rolland</p>
