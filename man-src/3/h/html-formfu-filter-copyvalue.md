---
title: "HTML::FormFu::Filter::CopyValue(3)"
name: "html-formfu-filter-copyvalue"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-filter-copyvalue/"
description: "HTML::FormFu::Filter::CopyValue – copy the value from another field"
---

<p>HTML::FormFu::Filter::CopyValue – copy the value from another field</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>   elements:
      - type: Text
        name: username
      - type: Text
        name: nickname
        filters:
           - type: CopyValue
             field: username</code></pre><h2>DESCRIPTION</h2>
<p>Filter copying the value of another field if the original value of this field is empty.</p> <h2>CAVEATS</h2>
<p>If the original field contains an invalid value (a value that will be constrained through a constraint) that invalid value will be copied to this field (the field with the CopyValue filter). So, the user has to change two fields, or you can remove the invalid value in a custom constraint.</p> <h2>AUTHOR</h2>
<p>Mario Minati, &quot;mario.minati@googlemail.com&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
