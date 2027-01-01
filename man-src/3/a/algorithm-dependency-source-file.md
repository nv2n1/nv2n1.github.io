---
title: "Algorithm::Dependency::Source::File(3)"
name: "algorithm-dependency-source-file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-dependency-source-file/"
description: "Algorithm::Dependency::Source::File – File source for dependency hierarchies"
---

<p>Algorithm::Dependency::Source::File – File source for dependency hierarchies</p> <h2>VERSION</h2>
<p>version 1.112</p> <h2>DESCRIPTION</h2>
<p>Algorithm::Dependency::Source::File implements a source where the items are stored in a flat file or a relatively simple format.</p> <h3>File Format</h3>
<p>The file should be an ordinary text file, consisting of a series of lines, with each line completely containing the information for a single item. Blank lines, or lines beginning with the hash character '#' will be ignored as comments.</p>
<p>For a single item line, only word characters will be used. A 'word character' consists of all letters and numbers, and the underscore '_' character. Anything that is not a word character will be assumed to be a separator.</p>
<p>The first word will be used as the name or id of the item, and any further words in the line will be used as other items that this one depends on. For example, all of the following are legal.</p>

<pre>  # A single item with no dependencies
  Foo
  # Another item that depends on the first one
  Bar Foo
  # Depending on multiple others
  Bin Foo Bar
  # We can use different separators
  One:Two|Three-Four+Five=Six Seven
  # We can also use multiple non-word characters as separators
  This&amp;*&amp;^*&amp;File:  is&amp; &amp; &amp; :::REALLY()Neat
</pre>
<p>From the examples above, it should be easy to create your own files.</p> <h2>METHODS</h2>
<p>This documents the methods differing from the ordinary Algorithm::Dependency::Source methods.</p> <h3>new $filename</h3>
<p>When constructing a new Algorithm::Dependency::Source::File object, an argument should be provided of the name of the file to use. The constructor will check that the file exists, and is readable, returning &quot;undef&quot; otherwise.</p> <h2>SEE ALSO</h2>
<p>Algorithm::Dependency</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Algorithm-Dependency&gt; (or bug-Algorithm-Dependency@rt.cpan.org &lt;mailto:bug-Algorithm-Dependency@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
