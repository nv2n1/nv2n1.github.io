---
title: "HTML::FormFu::OutputProcessor::Indent(3)"
name: "html-formfu-outputprocessor-indent"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-outputprocessor-indent/"
description: "HTML::FormFu::OutputProcessor::Indent – Nicely Indent HTML Output"
---

<p>HTML::FormFu::OutputProcessor::Indent – Nicely Indent HTML Output</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    output_processors:
      - Indent</code></pre><h2>METHODS</h2> <h3>indent</h3>
<p>Arguments: $string</p>
<p>Default Value: &quot;\t&quot;</p>
<p>The string to be used to indent the HTML.</p> <h3>preserve_tags</h3>
<p>Arguments: \@tags</p>
<p>Default Value: ['pre', 'textarea']</p>
<p>An arrayref of tag names who's contents should not be processed.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::OutputProcessor</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
