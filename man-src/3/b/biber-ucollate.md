---
title: "Biber::UCollate(3)"
name: "biber-ucollate"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-ucollate/"
description: "Biber::UCollate – Biber::UCollate objects"
---

<p>Biber::UCollate – Biber::UCollate objects</p> <h3>new</h3>
<pre>  Instantiate new Unicode::Collate::Locale object with some extra reporting checks.
  We need this also so that we can chain some things during sorting object construction.
  Without an object, we would need to call a regular subroutine but due to the special
  semantics of Schwartzian transforms, we need to chain all sorting elements so that they return
  a boolean value (see Biber.pm). This is much tidier with Foo-&gt;new()-&gt;change()-&gt;cmp than
  with something messy like &quot;my $uc = create_uc_object; $uc-&gt;change()-&gt;cmp()&quot; etc.
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
