---
title: "MooseX::Types::Path::Tiny(3)"
name: "moosex-types-path-tiny"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-path-tiny/"
description: "MooseX::Types::Path::Tiny – Path::Tiny types and coercions for Moose"
---

<p>MooseX::Types::Path::Tiny – Path::Tiny types and coercions for Moose</p> <h2>VERSION</h2>
<p>version 0.012</p> <h2>SYNOPSIS</h2>
<pre><code>  ### specification of type constraint with coercion
  package Foo;
  use Moose;
  use MooseX::Types::Path::Tiny qw/Path Paths AbsPath/;
  has filename =&gt; (
    is =&gt; 'ro',
    isa =&gt; Path,
    coerce =&gt; 1,
  );
  has directory =&gt; (
    is =&gt; 'ro',
    isa =&gt; AbsPath,
    coerce =&gt; 1,
  );
  has filenames =&gt; (
    is =&gt; 'ro',
    isa =&gt; Paths,
    coerce =&gt; 1,
  );
  ### usage in code
  Foo-&gt;new( filename =&gt; 'foo.txt' ); # coerced to Path::Tiny
  Foo-&gt;new( directory =&gt; '.' ); # coerced to path('.')-&gt;absolute
  Foo-&gt;new( filenames =&gt; [qw/bar.txt baz.txt/] ); # coerced to ArrayRef[Path::Tiny]</code></pre><h2>DESCRIPTION</h2>
<p>This module provides Path::Tiny types for Moose. It handles two important types of coercion:</p>
<ul> <li>coercing objects with overloaded stringification</li> <li>coercing to absolute paths</li>
</ul>
<p>It also can check to ensure that files or directories exist.</p> <h2>SUBTYPES</h2>
<p>This module uses MooseX::Types to define the following subtypes.</p> <h3>Path</h3>
<p>&quot;Path&quot; ensures an attribute is a Path::Tiny object. Strings and objects with overloaded stringification may be coerced.</p> <h3>AbsPath</h3>
<p>&quot;AbsPath&quot; is a subtype of &quot;Path&quot; (above), but coerces to an absolute path.</p> <h3>File, AbsFile</h3>
<p>These are just like &quot;Path&quot; and &quot;AbsPath&quot;, except they check &quot;-f&quot; to ensure the file actually exists on the filesystem.</p> <h3>Dir, AbsDir</h3>
<p>These are just like &quot;Path&quot; and &quot;AbsPath&quot;, except they check &quot;-d&quot; to ensure the directory actually exists on the filesystem.</p> <h3>Paths, AbsPaths</h3>
<p>These are arrayrefs of &quot;Path&quot; and &quot;AbsPath&quot;, and include coercions from arrayrefs of strings.</p> <h2>CAVEATS</h2> <h3>Path vs File vs Dir</h3>
<p>&quot;Path&quot; just ensures you have a Path::Tiny object.</p>
<p>&quot;File&quot; and &quot;Dir&quot; check the filesystem. Don't use them unless that's really what you want.</p> <h3>Usage with File::Temp</h3>
<p>Be careful if you pass in a File::Temp object. Because the argument is stringified during coercion into a Path::Tiny object, no reference to the original File::Temp argument is held. Be sure to hold an external reference to it to avoid immediate cleanup of the temporary file or directory at the end of the enclosing scope.</p>
<p>A better approach is to use Path::Tiny's own &quot;tempfile&quot; or &quot;tempdir&quot; constructors, which hold the reference for you.</p>

<pre>    Foo-&gt;new( filename =&gt; Path::Tiny-&gt;tempfile );
</pre> <h2>SEE ALSO</h2>
<ul> <li>Path::Tiny</li> <li>Moose::Manual::Types</li> <li>Types::Path::Tiny</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types-Path-Tiny&gt; (or bug-MooseX-Types-Path-Tiny@rt.cpan.org &lt;mailto:bug-MooseX-Types-Path-Tiny@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot;.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Toby Inkster &lt;mail@tobyinkster.co.uk&gt;</li> <li>Demian Riccardi &lt;dde@ornl.gov&gt;</li> <li>Gregory Oschwald &lt;goschwald@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
