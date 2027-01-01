---
title: "Moose::Cookbook::Basics::Document_AugmentAndInner(3)"
name: "moose-cookbook-basics-document_augmentandinner"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-basics-document_augmentandinner/"
description: "Moose::Cookbook::Basics::Document_AugmentAndInner – The augment modifier, which turns normal method overriding \"inside-out\""
---

<p>Moose::Cookbook::Basics::Document_AugmentAndInner – The augment modifier, which turns normal method overriding &quot;inside-out&quot;</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Document::Page;
  use Moose;
  has 'body' =&gt; ( is =&gt; 'rw', isa =&gt; 'Str', default =&gt; sub {''} );
  sub create {
      my $self = shift;
      $self-&gt;open_page;
      inner();
      $self-&gt;close_page;
  }
  sub append_body {
      my ( $self, $appendage ) = @_;
      $self-&gt;body( $self-&gt;body . $appendage );
  }
  sub open_page  { (shift)-&gt;append_body('&lt;page&gt;') }
  sub close_page { (shift)-&gt;append_body('&lt;/page&gt;') }
  package Document::PageWithHeadersAndFooters;
  use Moose;
  extends 'Document::Page';
  augment 'create' =&gt; sub {
      my $self = shift;
      $self-&gt;create_header;
      inner();
      $self-&gt;create_footer;
  };
  sub create_header { (shift)-&gt;append_body('&lt;header/&gt;') }
  sub create_footer { (shift)-&gt;append_body('&lt;footer/&gt;') }
  package TPSReport;
  use Moose;
  extends 'Document::PageWithHeadersAndFooters';
  augment 'create' =&gt; sub {
      my $self = shift;
      $self-&gt;create_tps_report;
      inner();
  };
  sub create_tps_report {
      (shift)-&gt;append_body('&lt;report type="tps"/&gt;');
  }
  # &lt;page&gt;&lt;header/&gt;&lt;report type="tps"/&gt;&lt;footer/&gt;&lt;/page&gt;
  my $report_xml = TPSReport-&gt;new-&gt;create;</code></pre><h2>DESCRIPTION</h2>
<p>This recipe shows how the &quot;augment&quot; method modifier works. This modifier reverses the normal subclass to parent method resolution order. With an &quot;augment&quot; modifier the <i>least</i> specific method is called first. Each successive call to &quot;inner&quot; descends the inheritance tree, ending at the most specific subclass.</p>
<p>The &quot;augment&quot; modifier lets you design a parent class that can be extended in a specific way. The parent provides generic wrapper functionality, and the subclasses fill in the details.</p>
<p>In the example above, we've created a set of document classes, with the most specific being the &quot;TPSReport&quot; class.</p>
<p>We start with the least specific class, &quot;Document::Page&quot;. Its create method contains a call to inner():</p>

<pre>  sub create {
      my $self = shift;
      $self-&gt;open_page;
      inner();
      $self-&gt;close_page;
  }
</pre>
<p>The &quot;inner&quot; function is exported by &quot;Moose&quot;, and is like &quot;super&quot; for augmented methods. When &quot;inner&quot; is called, Moose finds the next method in the chain, which is the &quot;augment&quot; modifier in &quot;Document::PageWithHeadersAndFooters&quot;. You'll note that we can call &quot;inner&quot; in our modifier:</p>

<pre>  augment 'create' =&gt; sub {
      my $self = shift;
      $self-&gt;create_header;
      inner();
      $self-&gt;create_footer;
  };
</pre>
<p>This finds the next most specific modifier, in the &quot;TPSReport&quot; class.</p>
<p>Finally, in the &quot;TPSReport&quot; class, the chain comes to an end:</p>

<pre>  augment 'create' =&gt; sub {
      my $self = shift;
      $self-&gt;create_tps_report;
      inner();
  };
</pre>
<p>We do call the &quot;inner&quot; function one more time, but since there is no more specific subclass, this is a no-op. Making this call means we can easily subclass &quot;TPSReport&quot; in the future.</p> <h2>CONCLUSION</h2>
<p>The &quot;augment&quot; modifier is a powerful tool for creating a set of nested wrappers. It's not something you will need often, but when you do, it is very handy.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
