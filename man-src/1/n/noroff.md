---
title: "noroff(1)"
name: "noroff"
section: "1"
letter: "n"
url: "/docs/linux/man/1-noroff/"
description: "noroff – format woven troff documentation"
---

<p>noroff – format woven <i>troff</i> documentation</p> <h2>SYNOPSIS</h2>
<pre><code>noroff [ groff options ] files ...</code></pre><h2>DESCRIPTION</h2>
<p><i>Noroff</i> formats documents that have been woven with <i>noweave -troff</i>. It passes on any options (flags) to <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), and treats any remaining non-option arguments as files to be processed. The <i>groff</i> options allow the easy invocation of the <i>gpic</i>, <i>gtbl</i>, and/or <i>geqn</i>, preprocessors.</p>
<p>If no options are supplied, it defaults to using the <b>-mm</b> macros, with PostScript output.</p> <h2>BUGS</h2>
<p>The shell script is probably still not as robust as it needs to be.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i>noweave</i>(1), <i>nodefs</i>(1), <i>cpif</i>(1) <br/> <i>Converting noweb markup to troff markup</i> in the file <b>src/shell/roff.nw</b> in the <i>noweb</i> distribution.</p> <h2>VERSION</h2>
<p>This man page is from <i>noweb</i> version 2.12.</p> <h2>AUTHOR</h2>
<p>Norman Ramsey, Tufts University. Internet address <b>Norman.Ramsey@tufts.edu</b>. <br/> Noweb home page at <b>http://www.cs.tufts.edu/~nr/noweb</b>.</p>

<p><i>Noroff</i> was written by Phil Bewig for SoftQuad <i>troff</i>, and enhanced and ported to GNU <i>troff</i> by Arnold Robbins.</p>
