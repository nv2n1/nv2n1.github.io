---

title: "t1rawafm(1)"
name: "t1rawafm"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t1rawafm/"
description: "t1rawafm – produce raw AFM metrics from a PostScript Type 1 font"
---

<p>t1rawafm – produce raw AFM metrics from a PostScript Type 1 font</p> <h2>SYNOPSIS</h2>
<pre><code>t1rawafm [OPTIONS...] [font [outputfile]]</code></pre><h2>DESCRIPTION</h2>
<p><b>T1rawafm</b> generates an AFM file with the information available in a PostScript Type 1 font. The AFM file will lack kerns, ligature information, and composite characters, but is otherwise usable. The AFM file is written to the standard output (but see the <b>--output</b> option). If no input font file is supplied, <b>t1rawafm</b> reads a PFA or PFB font from the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--output</b>=<i>file</i>, <b>-o</b> <i>file</i></dt> 
<dd>Send output to <i>file</i> instead of standard output.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number and some short non-warranty information and exit.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>T1rawafm</b> exits with value 0 if an AFM metrics file was successfully generated, and 1 otherwise.</p> <h2>SEE ALSO</h2>
<p><i>Adobe Type 1 Font Format</i>, <i>Adobe Font Metrics File Format Specification v4.1</i></p> <h2>AUTHOR</h2>
<p>Eddie Kohler (ekohler@gmail.com)</p>
