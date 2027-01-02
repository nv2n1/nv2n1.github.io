---
title: "MooseX::Storage::IO::AtomicFile(3)"
name: "moosex-storage-io-atomicfile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-storage-io-atomicfile/"
description: "MooseX::Storage::IO::AtomicFile – An Atomic File I/O role"
---

<p>MooseX::Storage::IO::AtomicFile – An Atomic File I/O role</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>  package Point;
  use Moose;
  use MooseX::Storage;
  with Storage('format' =&gt; 'JSON', 'io' =&gt; 'AtomicFile');
  has 'x' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  has 'y' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  1;
  my $p = Point-&gt;new(x =&gt; 10, y =&gt; 10);
  ## methods to load/store a class
  ## on the file system
  $p-&gt;store('my_point.json');
  my $p2 = Point-&gt;load('my_point.json');</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>load ($filename)</b></dt> 
 
<dt><b>store ($filename)</b></dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Storage&gt; (or bug-MooseX-Storage@rt.cpan.org &lt;mailto:bug-MooseX-Storage@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris.prather@iinteractive.com&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
