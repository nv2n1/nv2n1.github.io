---
title: "MooseX::Getopt::Dashes(3)"
name: "moosex-getopt-dashes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-getopt-dashes/"
description: "MooseX::Getopt::Dashes – convert underscores in attribute names to dashes"
---

<p>MooseX::Getopt::Dashes – convert underscores in attribute names to dashes</p> <h2>VERSION</h2>
<p>version 0.78</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::App;
  use Moose;
  with 'MooseX::Getopt::Dashes';
  # Will be called as --some-thingy, not --some_thingy
  has 'some_thingy' =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'Str',
      default =&gt; 'foo'
  );
  # Will be called as --another_thingy, not --another-thingy
  has 'another_thingy' =&gt; (
      traits   =&gt; [ 'Getopt' ],
      cmd_flag =&gt; 'another_thingy'
      is       =&gt; 'ro',
      isa      =&gt; 'Str',
      default  =&gt; 'foo'
  );
  # use as MooseX::Getopt</code></pre><h2>DESCRIPTION</h2>
<p>This is a version of MooseX::Getopt which converts underscores in attribute names to dashes when generating command line flags.</p>
<p>You can selectively disable this on a per-attribute basis by supplying a cmd_flag argument with the command flag you'd like for a given attribute. No underscore to dash replacement will be done on the &quot;cmd_flag&quot;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Getopt&gt; (or bug-MooseX-Getopt@rt.cpan.org &lt;mailto:bug-MooseX-Getopt@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
