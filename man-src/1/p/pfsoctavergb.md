---
title: "pfsoctavergb(1)"
name: "pfsoctavergb"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsoctavergb/"
description: "pfsoctavergb – Process red, green and blue channels in pfs stream using Octave"
---

<p>pfsoctavergb – Process red, green and blue channels in pfs stream using Octave</p> <h2>SYNOPSIS</h2>
<pre><code>pfsoctavergb &lt;octave_program&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to execute a GNU Octave program on red, green and blue channels of each frame in the pfs stream. <i>octave_program</i> must be given in quotation marks (&quot;&quot;) and must not produce any output (it can output to stderr, not to stdout). Red, green and blue color channels are available in <i>octave_program</i> as <b>R</b>, <b>G</b> and <b>B</b> matrices.</p>
<p>Note: This command requires GNU Octave.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsinrgbe frames_%04d.hdr | pfsoctavergb &quot;R = R.^2; G = G.^2; B = B.^2;&quot; | pfsview</dt> 

</dl>
<p>Expand the dynamic range of a sequence of frames and show the result with pfsview.</p> <h2>BUGS</h2>
<p>Please report bugs and comments to Rafal Mantiuk &lt;mantiuk@mpi-sb.mpg.de&gt;.</p>
