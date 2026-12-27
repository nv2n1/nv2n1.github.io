---
title: "Pod::Perldoc::ToXml(3)"
name: "pod-perldoc-toxml"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-perldoc-toxml/"
description: "Pod::Perldoc::ToXml – let Perldoc render Pod as XML"
---

<p>Pod::Perldoc::ToXml – let Perldoc render Pod as XML</p> <h2>SYNOPSIS</h2>
<pre><code>  perldoc -o xml -d out.xml Some::Modulename</code></pre><h2>DESCRIPTION</h2>
<p>This is a &quot;plug-in&quot; class that allows Perldoc to use Pod::Simple::XMLOutStream as a formatter class.</p>
<p>This is actually a Pod::Simple::XMLOutStream subclass, and inherits all its options.</p>
<p>You have to have installed Pod::Simple::XMLOutStream (from the Pod::Simple dist), or this class won't work.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple::XMLOutStream, Pod::Simple, Pod::Perldoc</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Current maintainer: Mark Allen &quot;&lt;mallen@cpan.org&gt;&quot;</p>
<p>Past contributions from: brian d foy &quot;&lt;bdfoy@cpan.org&gt;&quot; Adriano R. Ferreira &quot;&lt;ferreira@cpan.org&gt;&quot;, Sean M. Burke &quot;&lt;sburke@cpan.org&gt;&quot;</p>
