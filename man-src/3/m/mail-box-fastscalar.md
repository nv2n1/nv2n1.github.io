---
title: "Mail::Box::FastScalar(3)"
name: "mail-box-fastscalar"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-fastscalar/"
description: "Mail::Box::FastScalar – fast alternative to IO::Scalar"
---

<p>Mail::Box::FastScalar – fast alternative to IO::Scalar</p> <h2>SYNOPSIS</h2>
<pre><code>  my $fh = Mail::Box::FastScalar-&gt;new;
  $fh-&gt;open(\my $out);
  my $fh = Mail::Box::FastScalar-&gt;new(\my $out);</code></pre><h2>DESCRIPTION</h2>
<p>Extremely fast IO::Scalar replacement - over 20x improvement in getline() and getlines() methods.</p>
<p>Contributed by &quot;Todd Richmond&quot; (&quot;richmond@proofpoint.com&quot;)</p> <h3>Warnings</h3>
<p>You cannot modify the original reference between calls unless you &quot;$obj-&quot;seek(1, 0)&gt; to reset the object - VERY rare usage case.</p>
<p>$/ must be &quot;undef&quot; or string - &quot;&quot; and \scalar unimplemented</p> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
