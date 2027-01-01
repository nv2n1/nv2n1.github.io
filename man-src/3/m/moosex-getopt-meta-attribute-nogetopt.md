---
title: "MooseX::Getopt::Meta::Attribute::NoGetopt(3)"
name: "moosex-getopt-meta-attribute-nogetopt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-getopt-meta-attribute-nogetopt/"
description: "MooseX::Getopt::Meta::Attribute::NoGetopt – Optional meta attribute for ignoring parameters"
---

<p>MooseX::Getopt::Meta::Attribute::NoGetopt – Optional meta attribute for ignoring parameters</p> <h2>VERSION</h2>
<p>version 0.78</p> <h2>SYNOPSIS</h2>
<pre><code>  package App;
  use Moose;
  with 'MooseX::Getopt';
  has 'data' =&gt; (
      metaclass =&gt; 'NoGetopt',  # do not attempt to capture this param
      is        =&gt; 'ro',
      isa       =&gt; 'Str',
      default   =&gt; 'file.dat',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is a custom attribute metaclass which can be used to specify that a specific attribute should <b>not</b> be processed by &quot;MooseX::Getopt&quot;. All you need to do is specify the &quot;NoGetopt&quot; metaclass.</p>

<pre>  has 'foo' =&gt; (metaclass =&gt; 'MooseX::Getopt::Meta::Attribute::NoGetopt', ... );
</pre> <h3>Use 'traits' instead of 'metaclass'</h3>
<p>You should rarely need to explicitly set the attribute metaclass. It is much preferred to simply provide a trait (a role applied to the attribute metaclass), which allows other code to further modify the attribute by applying additional roles.</p>
<p>Therefore, you should first try to do this:</p>

<pre>  has 'foo' =&gt; (traits =&gt; ['NoGetopt', ...], ...);
</pre> <h3>Custom Metaclass alias</h3>
<p>This now takes advantage of the Moose 0.19 feature to support custom attribute metaclass. This means you can also use this as the <b>NoGetopt</b> alias, like so:</p>

<pre>  has 'foo' =&gt; (metaclass =&gt; 'NoGetopt', cmd_flag =&gt; 'f');
</pre> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Getopt&gt; (or bug-MooseX-Getopt@rt.cpan.org &lt;mailto:bug-MooseX-Getopt@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
