---
title: "HTML::FormFu::Filter::CompoundSprintf(3)"
name: "html-formfu-filter-compoundsprintf"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-filter-compoundsprintf/"
description: "HTML::FormFu::Filter::CompoundSprintf – CompoundSprintf filter"
---

<p>HTML::FormFu::Filter::CompoundSprintf – CompoundSprintf filter</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    element:
      - type: Multi
        name: date
        elements:
          - name: day
          - name: month
          - name: year
        filter:
          - type: CompoundSprintf
            sprintf: '%02d-%02d-%04d'
    # get the compound-value
    my $date = $form-&gt;param_value('date');</code></pre><h2>DESCRIPTION</h2>
<p>For use with a HTML::FormFu::Element::Multi group of fields.</p>
<p>Uses a sprintf pattern to join the input from several fields into a single value.</p> <h2>METHODS</h2> <h3>sprintf</h3>
<p>Arguments: $string</p>
<p>&quot;sprintf&quot; pattern used to join the individually submitted parts. The pattern is passed to the perl-core &quot;sprintf&quot; function.</p> <h3>field_order</h3>
<p>Inherited. See &quot;field_order&quot; in HTML::FormFu::Filter::_Compound for details.</p>

<pre>    ---
    element:
      - type: Multi
        name: date
        elements:
          - name: month
          - name: day
          - name year
        filter:
          - type: CompoundSprintf
            field_order:
              - day
              - month
              - year
</pre> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
