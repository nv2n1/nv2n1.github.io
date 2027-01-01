---
title: "HTML::FormFu::Filter::CompoundJoin(3)"
name: "html-formfu-filter-compoundjoin"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-filter-compoundjoin/"
description: "HTML::FormFu::Filter::CompoundJoin – CompoundJoin filter"
---

<p>HTML::FormFu::Filter::CompoundJoin – CompoundJoin filter</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    element:
      - type: Multi
        name: address
        elements:
          - name: number
          - name: street
        filter:
          - type: CompoundJoin
    # get the compound-value
    my $address = $form-&gt;param_value('address');</code></pre><h2>DESCRIPTION</h2>
<p>For use with a HTML::FormFu::Element::Multi group of fields.</p>
<p>Joins the input from several fields into a single value.</p> <h2>METHODS</h2> <h3>join</h3>
<p>Arguments: $string</p>
<p>Default Value: ' '</p>
<p>String used to join the individually submitted parts. Defaults to a single space.</p> <h3>field_order</h3>
<p>Inherited. See &quot;field_order&quot; in HTML::FormFu::Filter::_Compound for details.</p>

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
