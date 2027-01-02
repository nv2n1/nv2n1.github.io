---
title: "MooseX::Types::Path::Class(3)"
name: "moosex-types-path-class"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-path-class/"
description: "MooseX::Types::Path::Class – A Path::Class type library for Moose"
---

<p>MooseX::Types::Path::Class – A Path::Class type library for Moose</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Moose;
  use MooseX::Types::Path::Class;
  with 'MooseX::Getopt';  # optional
  has 'dir' =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; 'Path::Class::Dir',
      required =&gt; 1,
      coerce   =&gt; 1,
  );
  has 'file' =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; 'Path::Class::File',
      required =&gt; 1,
      coerce   =&gt; 1,
  );
  # these attributes are coerced to the
  # appropriate Path::Class objects
  MyClass-&gt;new( dir =&gt; '/some/directory/', file =&gt; '/some/file' );</code></pre><h2>DESCRIPTION</h2>
<p>MooseX::Types::Path::Class creates common Moose types, coercions and option specifications useful for dealing with Path::Class objects as Moose attributes.</p>
<p>Coercions (see Moose::Util::TypeConstraints) are made from both &quot;Str&quot; and &quot;ArrayRef&quot; to both Path::Class::Dir and Path::Class::File objects. If you have MooseX::Getopt installed, the &quot;Getopt&quot; option type (&quot;=s&quot;) will be added for both Path::Class::Dir and Path::Class::File.</p> <h2>EXPORTS</h2>
<p>None of these are exported by default. They are provided via MooseX::Types.</p>
<dl> 
<dt>Dir, File</dt> 
<dd>These exports can be used instead of the full class names. Example:  <pre>  package MyClass;
  use Moose;
  use MooseX::Types::Path::Class qw(Dir File);
  has 'dir' =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Dir,
      required =&gt; 1,
      coerce   =&gt; 1,
  );
  has 'file' =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; File,
      required =&gt; 1,
      coerce   =&gt; 1,
  );
    </pre> <p>Note that there are no quotes around &quot;Dir&quot; or &quot;File&quot;.</p> </dd> 
<dt>is_Dir($value), is_File($value)</dt> 
<dd>Returns true or false based on whether $value is a valid &quot;Dir&quot; or &quot;File&quot;.</dd> 
<dt>to_Dir($value), to_File($value)</dt> 
<dd>Attempts to coerce $value to a &quot;Dir&quot; or &quot;File&quot;. Returns the coerced value or false if the coercion failed.</dd>
</dl> <h2>SEE ALSO</h2>
<p>MooseX::Types::Path::Class::MoreCoercions, MooseX::FileAttribute, MooseX::Types::URI</p> <h2>DEPENDENCIES</h2>
<p>Moose, MooseX::Types, Path::Class</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types-Path-Class&gt; (or bug-MooseX-Types-Path-Class@rt.cpan.org &lt;mailto:bug-MooseX-Types-Path-Class@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Todd Hepler &lt;thepler@employees.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Jonathan Rockway &lt;jon@jrock.us&gt;</li> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Todd Hepler.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
