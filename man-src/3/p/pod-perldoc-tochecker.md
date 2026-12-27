---
title: "Pod::Perldoc::ToChecker(3)"
name: "pod-perldoc-tochecker"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-perldoc-tochecker/"
description: "Pod::Perldoc::ToChecker – let Perldoc check Pod for errors"
---

<p>Pod::Perldoc::ToChecker – let Perldoc check Pod for errors</p> <h2>SYNOPSIS</h2>
<pre><code>  % perldoc -o checker SomeFile.pod
  No Pod errors in SomeFile.pod
  (or an error report)</code></pre><h2>DESCRIPTION</h2>
<p>This is a &quot;plug-in&quot; class that allows Perldoc to use Pod::Simple::Checker as a &quot;formatter&quot; class (or if that is not available, then Pod::Checker), to check for errors in a given Pod file.</p>
<p>This is actually a Pod::Simple::Checker (or Pod::Checker) subclass, and inherits all its options.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple::Checker, Pod::Simple, Pod::Checker, Pod::Perldoc</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Current maintainer: Mark Allen &quot;&lt;mallen@cpan.org&gt;&quot;</p>
<p>Past contributions from: brian d foy &quot;&lt;bdfoy@cpan.org&gt;&quot; Adriano R. Ferreira &quot;&lt;ferreira@cpan.org&gt;&quot;, Sean M. Burke &quot;&lt;sburke@cpan.org&gt;&quot;</p>
