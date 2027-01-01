---
title: "MooseX::Getopt::Meta::Attribute::Trait::NoGetopt(3)"
name: "moosex-getopt-meta-attribute-trait-nogetopt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-getopt-meta-attribute-trait-nogetopt/"
description: "MooseX::Getopt::Meta::Attribute::Trait::NoGetopt – Optional meta attribute trait for ignoring parameters"
---

<p>MooseX::Getopt::Meta::Attribute::Trait::NoGetopt – Optional meta attribute trait for ignoring parameters</p> <h2>VERSION</h2>
<p>version 0.78</p> <h2>SYNOPSIS</h2>
<pre><code>  package App;
  use Moose;
  with 'MooseX::Getopt';
  has 'data' =&gt; (
      traits  =&gt; [ 'NoGetopt' ],  # do not attempt to capture this param
      is      =&gt; 'ro',
      isa     =&gt; 'Str',
      default =&gt; 'file.dat',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is a custom attribute metaclass trait which can be used to specify that a specific attribute should <b>not</b> be processed by &quot;MooseX::Getopt&quot;. All you need to do is specify the &quot;NoGetopt&quot; metaclass trait.</p>

<pre>  has 'foo' =&gt; (traits =&gt; [ 'NoGetopt', ... ], ... );
</pre> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Getopt&gt; (or bug-MooseX-Getopt@rt.cpan.org &lt;mailto:bug-MooseX-Getopt@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
