---
title: "Pod::Perldoc::ToNroff(3)"
name: "pod-perldoc-tonroff"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-perldoc-tonroff/"
description: "Pod::Perldoc::ToNroff – let Perldoc convert Pod to nroff"
---

<p>Pod::Perldoc::ToNroff – let Perldoc convert Pod to nroff</p> <h2>SYNOPSIS</h2>
<pre><code>  perldoc -o nroff -d something.3 Some::Modulename</code></pre><h2>DESCRIPTION</h2>
<p>This is a &quot;plug-in&quot; class that allows Perldoc to use Pod::Man as a formatter class.</p>
<p>The following options are supported: center, date, fixed, fixedbold, fixeditalic, fixedbolditalic, quotes, release, section</p>
<p>Those options are explained in Pod::Man.</p>
<p>For example:</p>

<pre>  perldoc -o nroff -w center:Pod -d something.3 Some::Modulename
</pre> <h2>CAVEAT</h2>
<p>This module may change to use a different pod-to-nroff formatter class in the future, and this may change what options are supported.</p> <h2>SEE ALSO</h2>
<p>Pod::Man, Pod::Perldoc, Pod::Perldoc::ToMan</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Current maintainer: Mark Allen &quot;&lt;mallen@cpan.org&gt;&quot;</p>
<p>Past contributions from: brian d foy &quot;&lt;bdfoy@cpan.org&gt;&quot; Adriano R. Ferreira &quot;&lt;ferreira@cpan.org&gt;&quot;, Sean M. Burke &quot;&lt;sburke@cpan.org&gt;&quot;</p>
