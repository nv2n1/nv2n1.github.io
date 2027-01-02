---
title: "MooseX::AttributeHelpers::Trait::Number(3)"
name: "moosex-attributehelpers-trait-number"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributehelpers-trait-number/"
description: "MooseX::AttributeHelpers::Trait::Number – simple numeric attribute"
---

<p>MooseX::AttributeHelpers::Trait::Number – simple numeric attribute</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>  package Real;
  use Moose;
  use MooseX::AttributeHelpers;
  
  has 'integer' =&gt; (
      metaclass =&gt; 'Number',
      is        =&gt; 'ro',
      isa       =&gt; 'Int',
      default   =&gt; sub { 5 },
      provides  =&gt; {
          set =&gt; 'set',
          add =&gt; 'add',
          sub =&gt; 'sub',
          mul =&gt; 'mul',
          div =&gt; 'div',
          mod =&gt; 'mod',
          abs =&gt; 'abs',
      }
  );
  my $real = Real-&gt;new();
  $real-&gt;add(5); # same as $real-&gt;integer($real-&gt;integer + 5);
  $real-&gt;sub(2); # same as $real-&gt;integer($real-&gt;integer - 2);</code></pre><h2>DESCRIPTION</h2>
<p>This provides a simple numeric attribute, which supports most of the basic math operations.</p> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 
 
<dt><b>helper_type</b></dt> 
 
<dt><b>method_constructors</b></dt> 

</dl> <h2>PROVIDED METHODS</h2>
<p>It is important to note that all those methods do in place modification of the value stored in the attribute.</p>
<dl> 
<dt><i>set ($value)</i></dt> 
<dd>Alternate way to set the value.</dd> 
<dt><i>add ($value)</i></dt> 
<dd>Adds the current value of the attribute to $value.</dd> 
<dt><i>sub ($value)</i></dt> 
<dd>Subtracts the current value of the attribute to $value.</dd> 
<dt><i>mul ($value)</i></dt> 
<dd>Multiplies the current value of the attribute to $value.</dd> 
<dt><i>div ($value)</i></dt> 
<dd>Divides the current value of the attribute to $value.</dd> 
<dt><i>mod ($value)</i></dt> 
<dd>Modulus the current value of the attribute to $value.</dd> 
<dt><i>abs</i></dt> 
<dd>Sets the current value of the attribute to its absolute value.</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-AttributeHelpers&gt; (or bug-MooseX-AttributeHelpers@rt.cpan.org &lt;mailto:bug-MooseX-AttributeHelpers@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p>
<p>Robert Boone</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Stevan Little and Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
