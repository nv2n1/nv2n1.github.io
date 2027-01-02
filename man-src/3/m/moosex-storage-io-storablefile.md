---
title: "MooseX::Storage::IO::StorableFile(3)"
name: "moosex-storage-io-storablefile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-storage-io-storablefile/"
description: "MooseX::Storage::IO::StorableFile – An Storable File I/O role"
---

<p>MooseX::Storage::IO::StorableFile – An Storable File I/O role</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>  package Point;
  use Moose;
  use MooseX::Storage;
  with Storage('io' =&gt; 'StorableFile');
  has 'x' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  has 'y' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  1;
  my $p = Point-&gt;new(x =&gt; 10, y =&gt; 10);
  ## methods to load/store a class
  ## on the file system
  $p-&gt;store('my_point');
  my $p2 = Point-&gt;load('my_point');</code></pre><h2>DESCRIPTION</h2>
<p>This module will &quot;load&quot; and &quot;store&quot; Moose classes using Storable. It uses &quot;Storable::nstore&quot; by default so that it can be easily used across machines or just locally.</p>
<p>One important thing to note is that this module does not mix well with the other Format modules. Since Storable serialized perl data structures in it's own format, those roles are largely unnecessary.</p>
<p>However, there is always the possibility that having a set of &quot;freeze/thaw&quot; hooks can be useful, so because of that this module will attempt to use &quot;freeze&quot; or &quot;thaw&quot; if that method is available. Of course, you should be careful when doing this as it could lead to all sorts of hairy issues. But you have been warned.</p> <h2>METHODS</h2>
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
