---
title: "HTML::FormFu::Role::Filter::Compound(3)"
name: "html-formfu-role-filter-compound"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-role-filter-compound/"
description: "HTML::FormFu::Role::Filter::Compound – Role for Compound filters"
---

<p>HTML::FormFu::Role::Filter::Compound – Role for Compound filters</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>METHODS</h2> <h3>field_order</h3>
<p>Arguments: \@order</p>
<p>If the submitted parts should be joined in an order different than that of the order of the fields, you must provide an arrayref containing the names, in the order they should be joined.</p>

<pre>    ---
    element:
      - type: Multi
        name: address
        elements:
          - name: street
          - name: number
        filter:
          - type: CompoundJoin
            field_order:
              - number
              - street
</pre> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
