---
title: "Algorithm::Dependency::Source::HoA(3)"
name: "algorithm-dependency-source-hoa"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-dependency-source-hoa/"
description: "Algorithm::Dependency::Source::HoA – Source for a HASH of ARRAYs"
---

<p>Algorithm::Dependency::Source::HoA – Source for a HASH of ARRAYs</p> <h2>VERSION</h2>
<p>version 1.112</p> <h2>SYNOPSIS</h2>
<pre><code>  # The basic data structure
  my $deps = {
      foo =&gt; [ 'bar', 'baz' ],
      bar =&gt; [],
      baz =&gt; [ 'bar' ],
      };
  
  # Create the source from it
  my $Source = Algorithm::Dependency::Source::HoA-&gt;new( $deps );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Algorithm::Dependency::Source::HoA&quot; implements a source where the items names are provided in the most simple form, a reference to a &quot;HASH&quot; of &quot;ARRAY&quot; references.</p> <h2>METHODS</h2>
<p>This documents the methods differing from the ordinary Algorithm::Dependency::Source methods.</p> <h3>new $filename</h3>
<p>When constructing a new &quot;Algorithm::Dependency::Source::HoA&quot; object, an argument should be provided of a reference to a HASH of ARRAY references, containing the names of other HASH elements.</p>
<p>Returns the object, or &quot;undef&quot; if the structure is not correct.</p> <h2>SEE ALSO</h2>
<p>Algorithm::Dependency, Algorithm::Dependency::Source</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Algorithm-Dependency&gt; (or bug-Algorithm-Dependency@rt.cpan.org &lt;mailto:bug-Algorithm-Dependency@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
