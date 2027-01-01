---
title: "Test::Inline::Extract(3)"
name: "test-inline-extract"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-inline-extract/"
description: "Test::Inline::Extract – Extract relevant Pod sections from source code."
---

<p>Test::Inline::Extract – Extract relevant Pod sections from source code.</p> <h2>VERSION</h2>
<p>version 2.214</p> <h2>DESCRIPTION</h2>
<p>The Test::Inline::Extract package extracts content interesting to Test::Inline from source files.</p> <h2>METHODS</h2> <h3>new $file | \$source</h3>
<p>The &quot;new&quot; constructor creates a new Extract object. It is passed either a file name from which the source code would be loaded, or a reference to a string that directly contains source code.</p>
<p>Returns a new &quot;Test::Inline::Extract&quot; object or &quot;undef&quot; on error.</p> <h3>elements</h3>
<pre>  my $elements = $Extract-&gt;elements;
</pre>
<p>The &quot;elements&quot; method extracts from the Pod any parts of the file that are relevant to the extraction and generation process of &quot;Test::Inline&quot;.</p>
<p>The elements will be either a package statements, or a section of inline unit tests. They will only be returned if there is at least one section of inline unit tests.</p>
<p>Returns a reference to an array of package strings and sections of inline unit tests. Returns false if there are no sections containing inline unit tests.</p> <h2>TO DO</h2>
<p>- For certain very complex cases, add a more intensive alternative parser based on PPI</p> <h2>SUPPORT</h2>
<p>See the main SUPPORT section.</p>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-Inline&gt; (or bug-Test-Inline@rt.cpan.org &lt;mailto:bug-Test-Inline@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
