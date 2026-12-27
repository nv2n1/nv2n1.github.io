---
title: "Pod::Perldoc::ToTerm(3)"
name: "pod-perldoc-toterm"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-perldoc-toterm/"
description: "Pod::Perldoc::ToTerm – render Pod with terminal escapes"
---

<p>Pod::Perldoc::ToTerm – render Pod with terminal escapes</p> <h2>SYNOPSIS</h2>
<pre><code>  perldoc -o term Some::Modulename</code></pre><h2>DESCRIPTION</h2>
<p>This is a &quot;plug-in&quot; class that allows Perldoc to use Pod::Text as a formatter class.</p>
<p>It supports the following options, which are explained in Pod::Text: alt, indent, loose, quotes, sentence, width</p>
<p>For example:</p>

<pre>  perldoc -o term -w indent:5 Some::Modulename
</pre> <h2>PAGER FORMATTING</h2>
<p>Depending on the platform, and because this class emits terminal escapes it will attempt to set the &quot;-R&quot; flag on your pager by injecting the flag into your environment variable for &quot;less&quot; or &quot;more&quot;.</p>
<p>On Windows and DOS, this class will not modify any environment variables.</p> <h2>CAVEAT</h2>
<p>This module may change to use a different text formatter class in the future, and this may change what options are supported.</p> <h2>SEE ALSO</h2>
<p>Pod::Text, Pod::Text::Termcap, Pod::Perldoc</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2017 Mark Allen.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p> <h2>AUTHOR</h2>
<p>Mark Allen &quot;&lt;mallen@cpan.org&gt;&quot;</p>
