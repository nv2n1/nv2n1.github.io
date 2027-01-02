---
title: "Types::Path::Tiny(3)"
name: "types-path-tiny"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-path-tiny/"
description: "Types::Path::Tiny – Path::Tiny types and coercions for Moose and Moo"
---

<p>Types::Path::Tiny – Path::Tiny types and coercions for Moose and Moo</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<p>Example with Moose:</p><pre><code>  ### specification of type constraint with coercion
  package Foo;
  use Moose;
  use Types::Path::Tiny qw/Path AbsPath/;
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
  ### usage in code
  Foo-&gt;new( filename =&gt; 'foo.txt' ); # coerced to Path::Tiny
  Foo-&gt;new( directory =&gt; '.' ); # coerced to path('.')-&gt;absolute</code></pre><p>Example with Moo:</p><pre><code>    ### specification of type constraint with coercion
    package Foo;
    use Moo;
    use Types::Path::Tiny qw/Path AbsPath/;
    has 'directory' =&gt; (
        is       =&gt; 'rw',
        isa      =&gt; AbsPath,
        required =&gt; 1,
        coerce   =&gt; AbsPath-&gt;coercion,
    );
    ### usage in code
    Foo-&gt;new( directory =&gt; '.' ); # coerced to path('.')-&gt;absolute</code></pre><h2>DESCRIPTION</h2>
<p>This module provides Path::Tiny types for Moose, Moo, etc.</p>
<p>It handles two important types of coercion:</p>
<ul> <li>coercing objects with overloaded stringification</li> <li>coercing to absolute paths</li>
</ul>
<p>It also can check to ensure that files or directories exist.</p> <h2>SUBTYPES</h2>
<p>This module uses Type::Tiny to define the following subtypes.</p> <h3>Path</h3>
<p>&quot;Path&quot; ensures an attribute is a Path::Tiny object. Strings and objects with overloaded stringification may be coerced.</p> <h3>AbsPath</h3>
<p>&quot;AbsPath&quot; is a subtype of &quot;Path&quot; (above), but coerces to an absolute path.</p> <h3>File, AbsFile</h3>
<p>These are just like &quot;Path&quot; and &quot;AbsPath&quot;, except they check &quot;-f&quot; to ensure the file actually exists on the filesystem.</p> <h3>Dir, AbsDir</h3>
<p>These are just like &quot;Path&quot; and &quot;AbsPath&quot;, except they check &quot;-d&quot; to ensure the directory actually exists on the filesystem.</p> <h2>CAVEATS</h2> <h3>Path vs File vs Dir</h3>
<p>&quot;Path&quot; just ensures you have a Path::Tiny object.</p>
<p>&quot;File&quot; and &quot;Dir&quot; check the filesystem. Don't use them unless that's really what you want.</p> <h3>Usage with File::Temp</h3>
<p>Be careful if you pass in a File::Temp object. Because the argument is stringified during coercion into a Path::Tiny object, no reference to the original File::Temp argument is held. Be sure to hold an external reference to it to avoid immediate cleanup of the temporary file or directory at the end of the enclosing scope.</p>
<p>A better approach is to use Path::Tiny's own &quot;tempfile&quot; or &quot;tempdir&quot; constructors, which hold the reference for you.</p>

<pre>    Foo-&gt;new( filename =&gt; Path::Tiny-&gt;tempfile );
</pre> <h2>SEE ALSO</h2>
<ul> <li>Path::Tiny</li> <li>Moose::Manual::Types</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/types-path-tiny/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/types-path-tiny&gt;</p>

<pre>  git clone https://github.com/dagolden/types-path-tiny.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Hobbestigrou &lt;hobbestigrou@erakis.eu&gt;</li> <li>Hobbestigrou &lt;natal.ngetal@novapost.fr&gt;</li> <li>Toby Inkster &lt;tobyink@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
