---
title: "Test::Inline::Content(3)"
name: "test-inline-content"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-inline-content/"
description: "Test::Inline::Content – Test::Inline 2 Content Handlers"
---

<p>Test::Inline::Content – Test::Inline 2 Content Handlers</p> <h2>VERSION</h2>
<p>version 2.214</p> <h2>DESCRIPTION</h2>
<p>One problem with the initial versions of Test::Inline 2 was the method by which it generated the script contents.</p>
<p>&quot;Test::Inline::Content&quot; provides a basic API by which more sophisticated extensions can be written to control the content of the generated scripts.</p> <h2>METHODS</h2> <h3>new</h3>
<p>A default implementation of the &quot;new&quot; method is provided that takes no parameters and creates a default (empty) object.</p>
<p>Returns a new &quot;Test::Inline::Content&quot; object.</p> <h3>process $Inline $Script</h3>
<p>The &quot;process&quot; method does the work of generating the script content. It takes as argument the parent Test::Inline object, and the completed Test::Inline::Script object for which the file is to be generated.</p>
<p>The default implementation returns only an empty script that dies with an appropriate error message.</p>
<p>Returns the content of the script as a string, or &quot;undef&quot; on error.</p> <h2>SUPPORT</h2>
<p>See the main SUPPORT section.</p>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-Inline&gt; (or bug-Test-Inline@rt.cpan.org &lt;mailto:bug-Test-Inline@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
