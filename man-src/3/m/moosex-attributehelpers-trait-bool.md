---
title: "MooseX::AttributeHelpers::Trait::Bool(3)"
name: "moosex-attributehelpers-trait-bool"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributehelpers-trait-bool/"
description: "MooseX::AttributeHelpers::Trait::Bool – simple boolean attribute"
---

<p>MooseX::AttributeHelpers::Trait::Bool – simple boolean attribute</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>  package Room;
  use Moose;
  use MooseX::AttributeHelpers;
  
  has 'is_lit' =&gt; (
      metaclass =&gt; 'Bool',
      is        =&gt; 'rw',
      isa       =&gt; 'Bool',
      default   =&gt; sub { 0 },
      provides  =&gt; {
          set     =&gt; 'illuminate',
          unset   =&gt; 'darken',
          toggle  =&gt; 'flip_switch',
          not     =&gt; 'is_dark'
      }
  );
  my $room = Room-&gt;new();
  $room-&gt;illuminate;     # same as $room-&gt;is_lit(1);
  $room-&gt;darken;         # same as $room-&gt;is_lit(0);
  $room-&gt;flip_switch;    # same as $room-&gt;is_lit(not $room-&gt;is_lit);
  return $room-&gt;is_dark; # same as !$room-&gt;is_lit</code></pre><h2>DESCRIPTION</h2>
<p>This provides a simple boolean attribute, which supports most of the basic math operations.</p> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 
 
<dt><b>helper_type</b></dt> 
 
<dt><b>method_constructors</b></dt> 
 
<dt><b>has_method_provider</b></dt> 
 
<dt><b>method_provider</b></dt> 

</dl> <h2>PROVIDED METHODS</h2>
<p>It is important to note that all those methods do in place modification of the value stored in the attribute.</p>
<dl> 
<dt><i>set</i></dt> 
<dd>Sets the value to 1.</dd> 
<dt><i>unset</i></dt> 
<dd>Set the value to 0.</dd> 
<dt><i>toggle</i></dt> 
<dd>Toggle the value. If it's true, set to false, and vice versa.</dd> 
<dt><i>not</i></dt> 
<dd>Equivalent of 'not $value'.</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-AttributeHelpers&gt; (or bug-MooseX-AttributeHelpers@rt.cpan.org &lt;mailto:bug-MooseX-AttributeHelpers@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p>
<p>Jason May</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Stevan Little and Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
