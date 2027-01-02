---
title: "MooseX::AttributeHelpers(3)"
name: "moosex-attributehelpers"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributehelpers/"
description: "MooseX::AttributeHelpers – (DEPRECATED) Extend your attribute interfaces"
---

<p>MooseX::AttributeHelpers – (DEPRECATED) Extend your attribute interfaces</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Moose;
  use MooseX::AttributeHelpers;
  has 'mapping' =&gt; (
      metaclass =&gt; 'Collection::Hash',
      is        =&gt; 'rw',
      isa       =&gt; 'HashRef[Str]',
      default   =&gt; sub { {} },
      provides  =&gt; {
          exists    =&gt; 'exists_in_mapping',
          keys      =&gt; 'ids_in_mapping',
          get       =&gt; 'get_mapping',
          set       =&gt; 'set_mapping',
      },
      curries  =&gt; {
          set       =&gt; { set_quantity =&gt; [ 'quantity' ] }
      }
  );
  # ...
  my $obj = MyClass-&gt;new;
  $obj-&gt;set_quantity(10);      # quantity =&gt; 10
  $obj-&gt;set_mapping(4, 'foo'); # 4 =&gt; 'foo'
  $obj-&gt;set_mapping(5, 'bar'); # 5 =&gt; 'bar'
  $obj-&gt;set_mapping(6, 'baz'); # 6 =&gt; 'baz'
  # prints 'bar'
  print $obj-&gt;get_mapping(5) if $obj-&gt;exists_in_mapping(5);
  # prints '4, 5, 6'
  print join ', ', $obj-&gt;ids_in_mapping;</code></pre><h2>DESCRIPTION</h2>
<p><b>This distribution is deprecated. The features it provides have been added to</b> <b>the Moose core code as Moose::Meta::Attribute::Native. This distribution</b> <b>should not be used by any new code.</b></p>
<p>While Moose attributes provide you with a way to name your accessors, readers, writers, clearers and predicates, this library provides commonly used attribute helper methods for more specific types of data.</p>
<p>As seen in the &quot;SYNOPSIS&quot;, you specify the extension via the &quot;metaclass&quot; parameter. Available meta classes are:</p> <h2>PARAMETERS</h2> <h3>provides</h3>
<p>This points to a hashref that uses &quot;provider&quot; for the keys and &quot;method&quot; for the values. The method will be added to the object itself and do what you want.</p> <h3>curries</h3>
<p>This points to a hashref that uses &quot;provider&quot; for the keys and has two choices for the value:</p>
<p>You can supply &quot;{method =&gt; [ @args ]}&quot; for the values. The method will be added to the object itself (always using @args as the beginning arguments).</p>
<p>Another approach to curry a method provider is to supply a coderef instead of an arrayref. The code ref takes $self, $body, and any additional arguments passed to the final method.</p>

<pre>  # ...
  curries =&gt; {
      grep =&gt; {
          times_with_day =&gt; sub {
              my ($self, $body, $datetime) = @_;
              $body-&gt;($self, sub { $_-&gt;ymd eq $datetime-&gt;ymd });
          }
      }
  }
  # ...
  $obj-&gt;times_with_day(DateTime-&gt;now); # takes datetime argument, checks day
</pre> <h2>METHOD PROVIDERS</h2>
<dl> 
<dt>Number</dt> 
<dd>Common numerical operations.</dd> 
<dt>String</dt> 
<dd>Common methods for string operations.</dd> 
<dt>Counter</dt> 
<dd>Methods for incrementing and decrementing a counter attribute.</dd> 
<dt>Bool</dt> 
<dd>Common methods for boolean values.</dd> 
<dt>Collection::Hash</dt> 
<dd>Common methods for hash references.</dd> 
<dt>Collection::ImmutableHash</dt> 
<dd>Common methods for inspecting hash references.</dd> 
<dt>Collection::Array</dt> 
<dd>Common methods for array references.</dd> 
<dt>Collection::List</dt> 
<dd>Common list methods for array references.</dd>
</dl> <h2>DEPRECATION NOTICE</h2>
<p>The functionality in this family of modules is now implemented in the Moose core as Moose::Meta::Attribute::Native. No more development is being done on MooseX::AttributeHelpers, so we encourage you to switch to native attribute traits.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-AttributeHelpers&gt; (or bug-MooseX-AttributeHelpers@rt.cpan.org &lt;mailto:bug-MooseX-AttributeHelpers@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Shawn M Moore &lt;sartak@gmail.com&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li> <li>Jason May &lt;jason.a.may@gmail.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Cory G Watson &lt;gphat@onemogin.com&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Robert Boone &lt;robo4288@gmail.com&gt;</li> <li>Bruno Vecchi &lt;vecchi.b@gmail.com&gt;</li> <li>Johannes Plunien &lt;plu@pqpq.de&gt;</li> <li>Mike Whitaker &lt;mike@altrion.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@weftsoar.net&gt;</li> <li>Paul Driver &lt;frodwith@gmail.com&gt;</li> <li>Robert 'phaylon' Sedlacek &lt;rs@474.at&gt;</li> <li>Evan Carroll &lt;me@evancarroll.com&gt;</li> <li>Dagfinn Ilmari Mannsaaker &lt;ilmari@ilmari.org&gt;</li> <li>Chris Prather &lt;cprather@hdpublishing.com&gt;</li> <li>Tom Lanyon &lt;tom@netspot.com.au&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>nperez &lt;nperez@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Stevan Little and Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
