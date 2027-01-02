---
title: "cpaninject(1)"
name: "cpaninject"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpaninject/"
description: "cpaninject – Inject a distribution for installation via the CPAN shell"
---

<p>cpaninject – Inject a distribution for installation via the CPAN shell</p> <h2>SYNOPSIS</h2>
<pre><code>  # Add the distribution
  cpaninject myperlmodule.tar.gz
  
  # And then install it from the cpan shell
  cpan&gt; install LOCAL/myperlmodule.tar.gz</code></pre><h2>DESCRIPTION</h2>
<p><b>cpaninject</b> is a small front-end application for the CPAN::Inject module.</p>
<p>It takes any arbitrary Perl distribution tarball (open source or otherwise) and injects it into the local CPAN file cache, smoothing some metadata files to make it look as if it came from CPAN.</p>
<p>It makes use the officially blessed &quot;Reserved Local CPAN Author&quot; id &quot;LOCAL&quot; as the author the distributions are added under.</p>
<p>To use the program, just run <i>cpaninject</i> <i>mytarball.tar.gz</i> to add it, then the CPAN shell to install it (with full automatic recursive dependency installation).</p>
<p>The key here being the recursive dependency installation, which you are now able to do even for installing non-CPAN modules.</p>
<p>This simplifies the installation process a little, and makes things easier on someone that just wants to install a single commercial or non-CPAN Perl module that might have a dozen or more CPAN dependencies.</p> <h2>SUPPORT</h2>
<p>All bugs should be filed via the bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CPAN-Inject&gt;</p>
<p>For other issues, or commercial enhancement and support, contact the author</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>CPAN::Mini::Inject</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
