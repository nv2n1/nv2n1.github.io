---
title: "Pod::Simple::DumpAsText(3)"
name: "pod-simple-dumpastext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-dumpastext/"
description: "Pod::Simple::DumpAsText – dump Pod-parsing events as text"
---

<p>Pod::Simple::DumpAsText -- dump Pod-parsing events as text</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -MPod::Simple::DumpAsText -e \
   "exit Pod::Simple::DumpAsText-&gt;filter(shift)-&gt;any_errata_seen" \
   thingy.pod</code></pre><h2>DESCRIPTION</h2>
<p>This class is for dumping, as text, the events gotten from parsing a Pod document. This class is of interest to people writing Pod formatters based on Pod::Simple. It is useful for seeing exactly what events you get out of some Pod that you feed in.</p>
<p>This is a subclass of Pod::Simple and inherits all its methods.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple::DumpAsXML</p>
<p>Pod::Simple</p> <h2>SUPPORT</h2>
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
