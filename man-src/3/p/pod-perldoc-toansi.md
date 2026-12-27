---
title: "Pod::Perldoc::ToANSI(3)"
name: "pod-perldoc-toansi"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-perldoc-toansi/"
description: "Pod::Perldoc::ToANSI – render Pod with ANSI color escapes"
---

<p>Pod::Perldoc::ToANSI – render Pod with ANSI color escapes</p> <h2>SYNOPSIS</h2>
<pre><code>  perldoc -o ansi Some::Modulename</code></pre><h2>DESCRIPTION</h2>
<p>This is a &quot;plug-in&quot; class that allows Perldoc to use Pod::Text as a formatter class.</p>
<p>It supports the following options, which are explained in Pod::Text: alt, indent, loose, quotes, sentence, width</p>
<p>For example:</p>

<pre>  perldoc -o term -w indent:5 Some::Modulename
</pre> <h2>CAVEAT</h2>
<p>This module may change to use a different text formatter class in the future, and this may change what options are supported.</p> <h2>SEE ALSO</h2>
<p>Pod::Text, Pod::Text::Color, Pod::Perldoc</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2011 Mark Allen. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Current maintainer: Mark Allen &quot;&lt;mallen@cpan.org&gt;&quot;</p>
<p>Past contributions from: brian d foy &quot;&lt;bdfoy@cpan.org&gt;&quot; Adriano R. Ferreira &quot;&lt;ferreira@cpan.org&gt;&quot;, Sean M. Burke &quot;&lt;sburke@cpan.org&gt;&quot;</p>
