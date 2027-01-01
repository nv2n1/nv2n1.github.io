---
title: "HTML::FormFu::Deflator::Callback(3)"
name: "html-formfu-deflator-callback"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-deflator-callback/"
description: "HTML::FormFu::Deflator::Callback – Callback deflator"
---

<p>HTML::FormFu::Deflator::Callback – Callback deflator</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    $field-&gt;deflator('Callback')-&gt;callback( \&amp;my_callback );
    ---
    elements:
      - type: Text
        name: foo
        deflators:
          - type: Callback
            callback: "main::my_deflator"</code></pre><h2>DESCRIPTION</h2>
<p>Callback deflator.</p> <h2>METHODS</h2> <h3>callback</h3>
<p>Arguments: \&amp;code-reference</p>
<p>Arguments: &quot;subroutine-name&quot;</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Deflator</p>
<p>HTML::FormFu::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
