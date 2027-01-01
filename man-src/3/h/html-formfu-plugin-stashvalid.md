---
title: "HTML::FormFu::Plugin::StashValid(3)"
name: "html-formfu-plugin-stashvalid"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-plugin-stashvalid/"
description: "HTML::FormFu::Plugin::StashValid – place valid params on form stash"
---

<p>HTML::FormFu::Plugin::StashValid – place valid params on form stash</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    # called on a form or block
    ---
    plugins:
      - type: StashValid
        names: ['field-names']
    # called on a field
    ---
    elements:
      - name: foo
        plugins:
          - StashValid</code></pre><h2>DESCRIPTION</h2>
<p>Run during the &quot;post_process&quot; in HTML::FormFu::Plugin hook (called during &quot;process&quot; in HTML::FormFu). If the named field(s) have a valid value after processing, that value is placed on the form stash, using the field-name as the stash-key.</p> <h2>METHODS</h2>
<p>Arrayref of field names, whose valid values should be stashed.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Plugin</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
