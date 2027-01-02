---
title: "tigr-glimmer(1)"
name: "tigr-glimmer"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tigr-glimmer/"
description: "tigr-glimmer – runs various programs of the TIGR Glimmer suite"
---

<p>tigr-glimmer – runs various programs of the TIGR Glimmer suite</p> <h2>SYNOPSIS</h2>
<pre><code>tigr-glimmer program [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>tigr-glimmer</b> wrapper to the TIGR Glimmer programs. This manual page was written for the Debian GNU/Linux distribution because upstream does not provide this wrapper and it was invented for Debian to avoid conflicts with other packages that might cause a name space pollution.</p>
<p><b>tigr-glimmer</b> is just a wrapper that invokes the various programs in the TIGR Glimmer software package. You can get more detailed documentation in /usr/share/doc/tigr-glimmer. Please note that the documentation there is a part of the former version Glimmer 2. The version Glimmer 3 has some features that were described in the notes.pdf document inside the documentation directory.</p>
<p>The following programs are included: anomaly, build-fixed, build-icm, entropy-profile, entropy-score, extract, glimmer3, long-orfs, multi-extract, score-fixed, start-codon-distrib, test, uncovered and window-acgt.</p> <h2>OPTIONS</h2>
<p>There are no options.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>tigr-glimmer build-icm</dt> 
 
<dt>tigr-glimmer long-orfs</dt> 

</dl> <h2>SEE ALSO</h2>
<p>For the pre previously packaged version Glimmer2 some text files from the documentation were turned to man pages for the Debian GNU/Linux distribution by Steffen Moeller &lt;moeller@debian.org&gt;</p> <h2>AUTHORS</h2>
<p>This manual page was written by Andreas Tille &lt;tille@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
