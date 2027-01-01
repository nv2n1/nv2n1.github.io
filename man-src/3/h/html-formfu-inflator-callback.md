---
title: "HTML::FormFu::Inflator::Callback(3)"
name: "html-formfu-inflator-callback"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-inflator-callback/"
description: "HTML::FormFu::Inflator::Callback – Callback inflator"
---

<p>HTML::FormFu::Inflator::Callback – Callback inflator</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    $field-&gt;inflator('Callback')-&gt;callback( \&amp;my_callback );
    ---
    elements:
      - type: Text
        name: foo
        inflators:
          - type: Callback
            callback: "main::my_inflator"</code></pre><h2>DESCRIPTION</h2>
<p>Callback inflator.</p> <h2>METHODS</h2> <h3>callback</h3>
<p>Arguments: \&amp;code-reference</p>
<p>Arguments: &quot;subroutine-name&quot;</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Inflator</p>
<p>HTML::FormFu::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
