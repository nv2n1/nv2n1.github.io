---
title: "Pod::PseudoPod::Checker(3)"
name: "pod-pseudopod-checker"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-pseudopod-checker/"
description: "Pod::PseudoPod::Checker – check the PseudoPod syntax of a document"
---

<p>Pod::PseudoPod::Checker -- check the PseudoPod syntax of a document</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::PseudoPod::Checker;
  my $checker = Pod::PseudoPod::Checker-&gt;new();
  ...
  $checker-&gt;parse_file('path/to/file.pod');</code></pre><h2>DESCRIPTION</h2>
<p>This class is for checking the syntactic validity of Pod. It works by basically acting like a simple-minded version of Pod::PseudoPod::Text that formats only the &quot;Pod Errors&quot; section (if Pod::PseudoPod even generates one for the given document). It's largely unchanged from Pod::Simple::Checker.</p> <h2>SEE ALSO</h2>
<p>Pod::PseudoPod, Pod::PseudoPod::Text, Pod::Checker</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2004 Sean M. Burke and Allison Randal. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke &quot;sburke@cpan.org&quot; and Allison Randal &lt;allison@perl.org&gt;</p>
