---
title: "Dir::Self(3)"
name: "dir-self"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dir-self/"
description: "Dir::Self – a __DIR__ constant for the directory your source file is in"
---

<p>Dir::Self – a __DIR__ constant for the directory your source file is in</p> <h2>SYNOPSIS</h2>
<pre><code>  use Dir::Self;
  
  use lib __DIR__ . "/lib";
  
  my $conffile = __DIR__ . "/config";</code></pre><h2>DESCRIPTION</h2>
<p>Perl has two pseudo-constants describing the current location in your source code, &quot;__FILE__&quot; and &quot;__LINE__&quot;. This module adds &quot;__DIR__&quot;, which expands to the directory your source file is in, as an absolute pathname.</p>
<p>This is useful if your code wants to access files in the same directory, like helper modules or configuration data. This is a bit like FindBin except it's not limited to the main program, i.e. you can also use it in modules. And it actually works.</p>
<p>As of version 0.10 each use of &quot;__DIR__&quot; recomputes the directory name; this ensures that files in different directories that share the same package name get correct results. If you don't want this, &quot;use Dir::Self qw(:static)&quot; will create a true &quot;__DIR__&quot; constant in your package that contains the directory name at the point of &quot;use&quot;.</p> <h2>AUTHOR</h2>
<p>Lukas Mai &lt;l.mai @web.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007, 2008, 2013 by Lukas Mai</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
