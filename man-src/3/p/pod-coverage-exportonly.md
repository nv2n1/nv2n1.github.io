---
title: "Pod::Coverage::ExportOnly(3)"
name: "pod-coverage-exportonly"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-coverage-exportonly/"
description: "Pod::Coverage::ExportOnly – subclass of Pod::Coverage than only examines exported functions"
---

<p>Pod::Coverage::ExportOnly – subclass of Pod::Coverage than only examines exported functions</p> <h2>SYNOPSIS</h2>
<pre><code>  # all in one invocation
  use Pod::Coverage::ExportOnly package =&gt; 'Fishy';
  # straight OO
  use Pod::Coverage::ExportOnly;
  my $pc = new Pod::Coverage::ExportOnly package =&gt; 'Pod::Coverage';
  print "We rock!" if $pc-&gt;coverage == 1;</code></pre><h2>DESCRIPTION</h2>
<p>This module extends Pod::Coverage to only check things explicitly set up for export by the Exporter or UNIVERSAL::exports modules. If you want full documentation we suggest you check the Pod::Coverage documentation</p> <h2>SEE ALSO</h2>
<p>Pod::Coverage, Exporter, UNIVERSAL::exports</p> <h2>AUTHORS</h2>
<p>Copyright (c) 2001 Richard Clamp, Michael Stevens. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
