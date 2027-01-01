---
title: "HTML::FormFu::Deflator::CompoundSplit(3)"
name: "html-formfu-deflator-compoundsplit"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-deflator-compoundsplit/"
description: "HTML::FormFu::Deflator::CompoundSplit – CompoundSplit deflator"
---

<p>HTML::FormFu::Deflator::CompoundSplit – CompoundSplit deflator</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    element:
      - type: Multi
        name: address
        elements:
          - name: number
          - name: street
        deflator:
          - type: CompoundSplit
    # set the default
    $form-&gt;get_field('address')-&gt;default( $address );</code></pre><h2>DESCRIPTION</h2>
<p>Deflator to allow you to set several field's values at once.</p>
<p>For use with a HTML::FormFu::Element::Multi group of fields.</p>
<p>A default value passed to the Multi field will be split according to the &quot;split&quot; setting, and its resulting parts passed to its child elements.</p> <h2>METHODS</h2> <h3>split</h3>
<p>Arguments: $regex</p>
<p>Default Value: &quot;qr/ +/&quot;</p>
<p>Regex used to split the default value. Defaults to a regex matching 1 or more space characters.</p> <h3>join</h3>
<p>Arguments: $string</p>
<p>Default Value: ' '</p>
<p>If splitting the value results in more parts than there are fields, any extra parts are joined again to form the value for the last field. The value of &quot;join&quot; is used to join these values.</p>
<p>Defaults to a single space.</p>
<p>For example, if the Multi element contains fields &quot;number&quot; and &quot;name&quot;, and is given the value &quot;10 Downing Street&quot;; when split this results in 3 parts: 10, &quot;Downing&quot; and &quot;Street&quot;. In this case, the 1st part, 10 is assigned to the first field, and the 2nd and 3rd parts are re-joined with a space to give the single value &quot;Downing Street&quot;, which is assigned to the 2nd field.</p> <h3>field_order</h3>
<p>Arguments: \@order</p>
<p>If the parts from the split value should be assigned to the fields in a different order, you must provide an arrayref containing the names, in the order they should be assigned to.</p>

<pre>    ---
    element:
      - type: Multi
        name: address
        elements:
          - name: street
          - name: number
        deflator:
          - type: CompoundSplit
            field_order:
              - number
              - street
</pre> <h2>AUTHOR</h2>
<p>Carl Franks</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
