---
title: "MooseX::Storage::Format::YAML(3)"
name: "moosex-storage-format-yaml"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-storage-format-yaml/"
description: "MooseX::Storage::Format::YAML – A YAML serialization role"
---

<p>MooseX::Storage::Format::YAML – A YAML serialization role</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>  package Point;
  use Moose;
  use MooseX::Storage;
  with Storage('format' =&gt; 'YAML');
  has 'x' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  has 'y' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  1;
  my $p = Point-&gt;new(x =&gt; 10, y =&gt; 10);
  ## methods to freeze/thaw into
  ## a specified serialization format
  ## (in this case YAML)
  # pack the class into a YAML string
  $p-&gt;freeze();
  # ----
  # __CLASS__: "Point"
  # x: 10
  # y: 10
  # unpack the JSON string into a class
  my $p2 = Point-&gt;thaw(&lt;&lt;YAML);
  ----
  __CLASS__: "Point"
  x: 10
  y: 10
  YAML</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>freeze</b></dt> 
 
<dt><b>thaw ($yaml)</b></dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Storage&gt; (or bug-MooseX-Storage@rt.cpan.org &lt;mailto:bug-MooseX-Storage@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris.prather@iinteractive.com&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
