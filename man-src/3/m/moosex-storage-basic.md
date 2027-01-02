---
title: "MooseX::Storage::Basic(3)"
name: "moosex-storage-basic"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-storage-basic/"
description: "MooseX::Storage::Basic – The simplest level of serialization"
---

<p>MooseX::Storage::Basic – The simplest level of serialization</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>  package Point;
  use Moose;
  use MooseX::Storage;
  with Storage;
  has 'x' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  has 'y' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  1;
  my $p = Point-&gt;new(x =&gt; 10, y =&gt; 10);
  ## methods to pack/unpack an
  ## object in perl data structures
  # pack the class into a hash
  $p-&gt;pack(); # { __CLASS__ =&gt; 'Point-0.01', x =&gt; 10, y =&gt; 10 }
  # unpack the hash into a class
  my $p2 = Point-&gt;unpack({ __CLASS__ =&gt; 'Point-0.01', x =&gt; 10, y =&gt; 10 });
  # unpack the hash, with injection of additional paramaters
  my $p3 = Point-&gt;unpack( $p-&gt;pack, inject =&gt; { x =&gt; 11 } );</code></pre><h2>DESCRIPTION</h2>
<p>This is the most basic form of serialization. This is used by default but the exported &quot;Storage&quot; function.</p> <h2>METHODS</h2>
<dl> 
<dt><b>pack ([ disable_cycle_check =</b> 1])&gt;</dt> 
<dd>Providing the &quot;disable_cycle_check&quot; argument disables checks for any cyclical references. The current implementation for this check is rather naive, so if you know what you are doing, you can bypass this check. <p>This trait is applied on a perl-case basis. To set this flag for all objects that inherit from this role, see MooseX::Storage::Traits::DisableCycleDetection.</p> </dd> 
<dt><b>unpack ($data [, inject =</b> { key =&gt; val, ... } ] )&gt;</dt> 
<dd>Providing the &quot;inject&quot; argument lets you supply additional arguments to the class' &quot;new&quot; function, or override ones from the serialized data.</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Storage&gt; (or bug-MooseX-Storage@rt.cpan.org &lt;mailto:bug-MooseX-Storage@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris.prather@iinteractive.com&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
