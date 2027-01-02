---
title: "lodscore(1)"
name: "lodscore"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lodscore/"
description: "lodscore – compares likelihoods at locally optimal theta"
---

<p>lodscore – compares likelihoods at locally optimal theta</p> <h2>SYNOPSIS</h2>
<pre><code>lodscore [options] ipedfile.dat pedfile.dat</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>lodscore</b> command. In fact this is a very raw intend to provide a manpage because the Debian GNU/Linux distribution requires each program to have a manpage. Any enhancement would be greatly apreciated.</p>
<p><b>lodscore</b> is part of the <b>fastlink</b> software package.</p>
<p><b>Lodscore</b> compares -2log(likelihood) at the locally optimal theta to -2log(likelihood) at a theta that is 1/2 in every component (i.e. each locus unlinked to all the rest). In LINKAGE ILINK more likelihood function evaluations are done after the last printed iteration line, but these likelihood function evaluations are unnecessary (see paper2.ps from the <i>fastlink-doc</i> Debian package for more details).</p>
 <h2>OPTIONS</h2>
<p>There might be options but I did not found any information about them. Please foreward any information about them to &lt;tille@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p>ilink(1), linkmap(1), mlink(1), unknown(1).</p> <h2>Word-Wide-Web:</h2>
<p>http://www.ncbi.nlm.nih.gov/CBBResearch/Schaffer/fastlink.html</p> <h2>AUTHOR:</h2>
<p><i>Alejandro Schaeffer</i> &lt;schaffer@helix.nih.gov&gt; and others</p>
<p>This manual page was written by Andreas Tille &lt;tille@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
