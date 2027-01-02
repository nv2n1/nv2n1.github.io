---
title: "URI::cpan(3)"
name: "uri-cpan"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-cpan/"
description: "URI::cpan – URLs that refer to things on the CPAN"
---

<p>URI::cpan – URLs that refer to things on the CPAN</p> <h2>VERSION</h2>
<p>version 1.009</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI::cpan;
  my $uri = URI-&gt;new('cpan:///distfile/RJBS/URI-cpan-1.000.tar.gz');
  $uri-&gt;author;       # =&gt; RJBS
  $uri-&gt;dist_name;    # =&gt; URI-cpan
  $uri-&gt;dist_version; # =&gt; 1.000</code></pre><p>Other forms of cpan: URI include:</p><pre><code>  cpan:///author/RJBS</code></pre><p>Reserved for likely future use are:</p><pre><code>  cpan:///dist
  cpan:///module
  cpan:///package</code></pre><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>WARNINGS</h2>
<p>URI objects are difficult to subclass, so I have not (yet?) taken the time to remove mutability from the objects. This means that you can probably alter a URI::cpan object into a state where it is no longer valid.</p>
<p>Please don't change the contents of these objects after construction.</p> <h2>SEE ALSO</h2>
<p>URI::cpan::author and URI::cpan::distfile</p> <h2>THANKS</h2>
<p>This code is derived from code written at Pobox.com by Hans Dieter Pearcey. Dieter helped thrash out this new implementation, too.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
