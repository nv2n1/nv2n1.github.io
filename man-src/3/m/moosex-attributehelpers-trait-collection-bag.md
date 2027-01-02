---
title: "MooseX::AttributeHelpers::Trait::Collection::Bag(3)"
name: "moosex-attributehelpers-trait-collection-bag"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributehelpers-trait-collection-bag/"
description: "MooseX::AttributeHelpers::Trait::Collection::Bag – Bag attribute"
---

<p>MooseX::AttributeHelpers::Trait::Collection::Bag – Bag attribute</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>  package Stuff;
  use Moose;
  use MooseX::AttributeHelpers;
  
  has 'word_histogram' =&gt; (
      metaclass =&gt; 'Collection::Bag',
      is        =&gt; 'ro',
      isa       =&gt; 'Bag', # optional ... as is defalt
      provides  =&gt; {
          'add'    =&gt; 'add_word',
          'get'    =&gt; 'get_count_for',            
          'empty'  =&gt; 'has_any_words',
          'count'  =&gt; 'num_words',
          'delete' =&gt; 'delete_word',
      }
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Bag attribute which provides a number of bag-like operations. See MooseX::AttributeHelpers::MethodProvider::Bag for more details.</p> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 
 
<dt><b>method_provider</b></dt> 
 
<dt><b>has_method_provider</b></dt> 
 
<dt><b>helper_type</b></dt> 
 
<dt><b>process_options_for_provides</b></dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-AttributeHelpers&gt; (or bug-MooseX-AttributeHelpers@rt.cpan.org &lt;mailto:bug-MooseX-AttributeHelpers@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Stevan Little and Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
