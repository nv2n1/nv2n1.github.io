---

title: "oggz-scan(1)"
name: "oggz-scan"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-scan/"
description: "oggz-scan – Scan an Ogg file and output characteristic landmarks"
---

<p>oggz-scan – Scan an Ogg file and output characteristic landmarks</p>
 <h2>SYNOPSIS</h2>
<p>oggz-scan [-k | --keyframe ] [-o filename | --output filename ] [-f format | --format format ] filename</p><p>oggz-scan [-h | --help ] [-v | --version ]</p><h2>Description</h2>
<p><b>oggz-scan</b> scans the content of an Ogg file and outputs timestamps of characteristic features.</p> <h2>Options</h2>
<p><b>oggz-scan</b> accepts the following options:</p>
 <h3>Output options</h3>
<dl> 
<dt>-o <b>filename</b>, --output <b>filename</b></dt> 
<dd>Write output to the specified <b>filename</b> instead of printing it to standard output.</dd> 
<dt>-f <b>format</b>, --format <b>format</b></dt> 
<dd>Write output in the specified <b>format</b>. Supported formats are plain, cmml, html. (Default: plain)</dd>
</dl> <h3>Feature options</h3>
<dl> 
<dt>-k, --keyframe</dt> 
<dd>Display timestamps of unforced Theora keyframes.</dd>
</dl> <h3>Miscellaneous options</h3>
<dl> 
<dt>-h, --help</dt> 
<dd>Display usage information and exit.</dd> 
<dt>-v, --version</dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Silvia Pfeiffer October 7, 2005;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005 CSIRO Australia</p>
 <h2>SEE ALSO</h2>
<p><b>oggz-dump</b><b>(1)</b>, <b>oggz-info</b><b>(1)</b>, <b>oggz-rip</b><b>(1)</b>, <b>oggz-validate</b><b>(1)</b></p>
