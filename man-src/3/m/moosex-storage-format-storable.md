---
title: "MooseX::Storage::Format::Storable(3)"
name: "moosex-storage-format-storable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-storage-format-storable/"
description: "MooseX::Storage::Format::Storable – A Storable serialization role"
---

<p>MooseX::Storage::Format::Storable – A Storable serialization role</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>  package Point;
  use Moose;
  use MooseX::Storage;
  with Storage('format' =&gt; 'Storable');
  has 'x' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  has 'y' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  1;
  my $p = Point-&gt;new(x =&gt; 10, y =&gt; 10);
  ## methods to freeze/thaw into
  ## a specified serialization format
  # pack the class with Storable
  my $storable_data = $p-&gt;freeze();
  # unpack the storable data into the class
  my $p2 = Point-&gt;thaw($storable_data);</code></pre><h2>DESCRIPTION</h2>
<p>This module will &quot;thaw&quot; and &quot;freeze&quot; Moose classes using Storable. It uses &quot;Storable::nfreeze&quot; by default so that it can be easily used in IPC scenarios across machines or just locally.</p>
<p>One important thing to note is that this module does not mix well with the IO modules. The structures that &quot;freeze&quot; and &quot;thaw&quot; deal with are Storable's memory representation, and (as far as I know) that is not easily just written onto a file. If you want file based serialization with Storable, the please look at the MooseX::Storage::IO::StorableFile role instead.</p> <h2>METHODS</h2>
<dl> 
<dt><b>freeze</b></dt> 
 
<dt><b>thaw ($stored)</b></dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Storage&gt; (or bug-MooseX-Storage@rt.cpan.org &lt;mailto:bug-MooseX-Storage@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris.prather@iinteractive.com&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
