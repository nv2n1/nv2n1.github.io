---
title: "MooseX::InsideOut(3)"
name: "moosex-insideout"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-insideout/"
description: "MooseX::InsideOut – inside-out objects with Moose"
---

<p>MooseX::InsideOut – inside-out objects with Moose</p> <h2>VERSION</h2>
<p>version 0.106</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Object;
  use MooseX::InsideOut;
  # ... normal Moose functionality
  # or ...
  package My::Subclass;
  use MooseX::InsideOut;
  extends 'Some::Other::Class';</code></pre><h2>DESCRIPTION</h2>
<p>MooseX::InsideOut provides metaroles for inside-out objects. That is, it sets up attribute slot storage somewhere other than inside $self. This means that you can extend non-Moose classes, whose internals you either don't want to care about or aren't hash-based.</p> <h2>METHODS</h2> <h3>init_meta</h3>
<p>Apply the instance metarole necessary for inside-out storage.</p> <h2>TODO</h2>
<ul> <li>dumping (for debugging purposes)</li> <li>serialization (for e.g. storable)</li> <li>(your suggestions here)</li>
</ul> <h2>AUTHOR</h2>
<p>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Hans Dieter Pearcey &lt;hdp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
