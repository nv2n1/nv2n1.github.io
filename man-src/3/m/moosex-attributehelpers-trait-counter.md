---
title: "MooseX::AttributeHelpers::Trait::Counter(3)"
name: "moosex-attributehelpers-trait-counter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributehelpers-trait-counter/"
description: "MooseX::AttributeHelpers::Trait::Counter – simple counter attribute"
---

<p>MooseX::AttributeHelpers::Trait::Counter – simple counter attribute</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyHomePage;
  use Moose;
  use MooseX::AttributeHelpers;
  
  has 'counter' =&gt; (
      metaclass =&gt; 'Counter',
      is        =&gt; 'ro',
      isa       =&gt; 'Num',
      default   =&gt; sub { 0 },
      provides  =&gt; {
          inc =&gt; 'inc_counter',
          dec =&gt; 'dec_counter',          
          reset =&gt; 'reset_counter',
      }
  );
  my $page = MyHomePage-&gt;new();
  $page-&gt;inc_counter; # same as $page-&gt;counter($page-&gt;counter + 1);
  $page-&gt;dec_counter; # same as $page-&gt;counter($page-&gt;counter - 1);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple counter attribute, which can be incremented and decremeneted.</p>
<p>If your attribute definition does not include any of <i>is</i>, <i>isa</i>, <i>default</i> or <i>provides</i> but does use the &quot;Counter&quot; metaclass, then this module applies defaults as in the &quot;SYNOPSIS&quot; above. This allows for a very basic counter definition:</p>

<pre>  has 'foo' =&gt; (metaclass =&gt; 'Counter');
  $obj-&gt;inc_foo;
</pre> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 
 
<dt><b>method_provider</b></dt> 
 
<dt><b>has_method_provider</b></dt> 
 
<dt><b>helper_type</b></dt> 
 
<dt><b>process_options_for_provides</b></dt> 
<dd>Run before its superclass method.</dd> 
<dt><b>check_provides_values</b></dt> 
<dd>Run after its superclass method.</dd>
</dl> <h2>PROVIDED METHODS</h2>
<p>It is important to note that all those methods do in place modification of the value stored in the attribute.</p>
<dl> 
<dt><i>set</i></dt> 
<dd>Set the counter to the specified value.</dd> 
<dt><i>inc</i></dt> 
<dd>Increments the value stored in this slot by 1. Providing an argument will cause the counter to be increased by specified amount.</dd> 
<dt><i>dec</i></dt> 
<dd>Decrements the value stored in this slot by 1. Providing an argument will cause the counter to be increased by specified amount.</dd> 
<dt><i>reset</i></dt> 
<dd>Resets the value stored in this slot to it's default value.</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-AttributeHelpers&gt; (or bug-MooseX-AttributeHelpers@rt.cpan.org &lt;mailto:bug-MooseX-AttributeHelpers@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Stevan Little and Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
