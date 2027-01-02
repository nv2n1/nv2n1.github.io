---
title: "pfsoctavelum(1)"
name: "pfsoctavelum"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsoctavelum/"
description: "pfsoctavelum – Process luminance in pfs stream using Octave"
---

<p>pfsoctavelum – Process luminance in pfs stream using Octave</p> <h2>SYNOPSIS</h2>
<pre><code>pfsoctavelum &lt;octave_program&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to execute a GNU Octave program on luminance channel of each frame in the pfs stream. <i>octave_program</i> must be given in quotation marks (&quot;&quot;) and must not produce any output (it can output to stderr, not to stdout). Color channels are scaled proportionaly to the luminance channel. Luminance channel is represented by matrix <i>Y</i>.</p>
<p>Note: This command requires GNU Octave.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsinrgbe frames_%04d.hdr | pfsoctavelum &quot;Y = conv2( Y, gaussian( 10, 1/5 )*gaussian( 10, 1/5 )', 'same' );&quot; | pfsview</dt> 

</dl>
<p>Blur the sequence of frames with gaussian blur and show the result with pfsview.</p> <h2>BUGS</h2>
<p>Please report bugs and comments to Rafal Mantiuk &lt;mantiuk@mpi-sb.mpg.de&gt;.</p>
