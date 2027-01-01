---
title: "Moose::Cookbook::Snack::Types(3)"
name: "moose-cookbook-snack-types"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-snack-types/"
description: "Moose::Cookbook::Snack::Types – Snippets of code for using Types and Type Constraints"
---

<p>Moose::Cookbook::Snack::Types – Snippets of code for using Types and Type Constraints</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Point;
  use Moose;
  has 'x' =&gt; ( isa =&gt; 'Int', is =&gt; 'ro' );
  has 'y' =&gt; ( isa =&gt; 'Int', is =&gt; 'rw' );
  package main;
  use Try::Tiny;
  my $point = try {
      Point-&gt;new( x =&gt; 'fifty', y =&gt; 'forty' );
  }
  catch {
      print "Oops: $_";
  };
  my $point;
  my $xval             = 'forty-two';
  my $xattribute       = Point-&gt;meta-&gt;find_attribute_by_name('x');
  my $xtype_constraint = $xattribute-&gt;type_constraint;
  if ( $xtype_constraint-&gt;check($xval) ) {
      $point = Point-&gt;new( x =&gt; $xval, y =&gt; 0 );
  }
  else {
      print "Value: $xval is not an " . $xtype_constraint-&gt;name . "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is the Point example from Moose::Cookbook::Basics::Point_AttributesAndSubclassing with type checking added.</p>
<p>If we try to assign a string value to an attribute that is an &quot;Int&quot;, Moose will die with an explicit error message. The error will include the attribute name, as well as the type constraint name and the value which failed the constraint check.</p>
<p>We use Try::Tiny to catch this error message.</p>
<p>Later, we get the Moose::Meta::TypeConstraint object from a Moose::Meta::Attribute and use the Moose::Meta::TypeConstraint to check a value directly.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Moose::Cookbook::Basics::Point_AttributesAndSubclassing</dt> 
 
<dt>Moose::Util::TypeConstraints</dt> 
 
<dt>Moose::Meta::Attribute</dt> 

</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
