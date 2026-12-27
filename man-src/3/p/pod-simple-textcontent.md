---
title: "Pod::Simple::TextContent(3)"
name: "pod-simple-textcontent"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-textcontent/"
description: "Pod::Simple::TextContent – get the text content of Pod"
---

<p>Pod::Simple::TextContent -- get the text content of Pod</p> <h2>SYNOPSIS</h2>
<pre><code> TODO
  perl -MPod::Simple::TextContent -e \
   "exit Pod::Simple::TextContent-&gt;filter(shift)-&gt;any_errata_seen" \
   thingy.pod</code></pre><h2>DESCRIPTION</h2>
<p>This class is that parses Pod and dumps just the text content. It is mainly meant for use by the Pod::Simple test suite, but you may find some other use for it.</p>
<p>This is a subclass of Pod::Simple and inherits all its methods.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple, Pod::Simple::Text, Pod::Spell</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the pod-people@perl.org mail list. Send an empty email to pod-people-subscribe@perl.org to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/perl-pod/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/perl-pod/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt;. But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
