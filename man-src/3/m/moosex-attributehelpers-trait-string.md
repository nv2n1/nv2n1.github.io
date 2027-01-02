---
title: "MooseX::AttributeHelpers::Trait::String(3)"
name: "moosex-attributehelpers-trait-string"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributehelpers-trait-string/"
description: "MooseX::AttributeHelpers::Trait::String – simple string attribute"
---

<p>MooseX::AttributeHelpers::Trait::String – simple string attribute</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyHomePage;
  use Moose;
  use MooseX::AttributeHelpers;
  
  has 'text' =&gt; (
      metaclass =&gt; 'String',
      is        =&gt; 'rw',
      isa       =&gt; 'Str',
      default   =&gt; sub { '' },
      provides  =&gt; {
          append =&gt; "add_text",
          replace =&gt; "replace_text",
      }
  );
  my $page = MyHomePage-&gt;new();
  $page-&gt;add_text("foo"); # same as $page-&gt;text($page-&gt;text . "foo");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple string attribute, to which mutating string operations can be applied more easily (no need to make an lvalue attribute metaclass or use temporary variables). Additional methods are provided for completion.</p>
<p>If your attribute definition does not include any of <i>is</i>, <i>isa</i>, <i>default</i> or <i>provides</i> but does use the &quot;String&quot; metaclass, then this module applies defaults as in the &quot;SYNOPSIS&quot; above. This allows for a very basic counter definition:</p>

<pre>  has 'foo' =&gt; (metaclass =&gt; 'String');
  $obj-&gt;append_foo;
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
<dt><i>inc</i></dt> 
<dd>Increments the value stored in this slot using the magical string autoincrement operator. Note that Perl doesn't provide analogeous behavior in &quot;--&quot;, so &quot;dec&quot; is not available.</dd> 
<dt><i>append</i> $string</dt> 
<dd>Append a string, like &quot;.=&quot;.</dd> 
<dt><i>prepend</i> $string</dt> 
<dd>Prepend a string.</dd> 
<dt><i>replace</i> $pattern $replacement</dt> 
<dd>Performs a regexp substitution (&quot;s&quot; in perlop). There is no way to provide the &quot;g&quot; flag, but code references will be accepted for the replacement, causing the regex to be modified with a single &quot;e&quot;. &quot;/smxi&quot; can be applied using the &quot;qr&quot; operator.</dd> 
<dt><i>match</i> $pattern</dt> 
<dd>Like <i>replace</i> but without the replacement. Provided mostly for completeness.</dd> 
<dt>&quot;chop&quot;</dt> 
<dd>&quot;chop&quot; in perlfunc</dd> 
<dt>&quot;chomp&quot;</dt> 
<dd>&quot;chomp&quot; in perlfunc</dd> 
<dt>&quot;clear&quot;</dt> 
<dd>Sets the string to the empty string (not the value passed to &quot;default&quot;).</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-AttributeHelpers&gt; (or bug-MooseX-AttributeHelpers@rt.cpan.org &lt;mailto:bug-MooseX-AttributeHelpers@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Stevan Little and Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
