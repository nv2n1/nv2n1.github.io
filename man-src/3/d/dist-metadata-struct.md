---
title: "Dist::Metadata::Struct(3)"
name: "dist-metadata-struct"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-metadata-struct/"
description: "Dist::Metadata::Struct – Enable Dist::Metadata for a data structure"
---

<p>Dist::Metadata::Struct – Enable Dist::Metadata for a data structure</p> <h2>VERSION</h2>
<p>version 0.927</p> <h2>SYNOPSIS</h2>
<pre><code>  my $dm = Dist::Metadata-&gt;new(struct =&gt; {
    files =&gt; {
      'lib/Mod.pm' =&gt; 'package Mod; sub something { ... }',
      'README'     =&gt; 'this is a fake dist, useful for testing',
    }
  });</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of Dist::Metadata::Dist to enable mocking up a dist from perl data structures.</p>
<p>This is mostly used for testing but might be useful if you already have an in-memory representation of a dist that you'd like to examine.</p>
<p>It's probably not very useful on it's own though, and should be used from &quot;new&quot; in Dist::Metadata.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $dist = Dist::Metadata::Struct-&gt;new(files =&gt; {
    'lib/Mod.pm' =&gt; 'package Mod; sub something { ... }',
  });
</pre>
<p>Accepts a &quot;files&quot; parameter that should be a hash of &quot;{ name =&gt; content, }&quot;. Content can be a string, a reference to a string, or an IO object.</p> <h3>default_file_spec</h3>
<p>&quot;Unix&quot; is the default for consistency/simplicity but &quot;file_spec&quot; can be overridden in the constructor.</p> <h3>file_content</h3>
<p>Returns the string content for the specified name.</p> <h3>find_files</h3>
<p>Returns the keys of the &quot;files&quot; hash.</p> <h2>AUTHOR</h2>
<p>Randy Stauner &lt;rwstauner@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
