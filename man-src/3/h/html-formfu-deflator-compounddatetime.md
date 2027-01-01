---
title: "HTML::FormFu::Deflator::CompoundDateTime(3)"
name: "html-formfu-deflator-compounddatetime"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-deflator-compounddatetime/"
description: "HTML::FormFu::Deflator::CompoundDateTime – CompoundDateTime deflator"
---

<p>HTML::FormFu::Deflator::CompoundDateTime – CompoundDateTime deflator</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    element:
      - type: Multi
        name: date
        elements:
          - name: day
          - name: month
          - name: year
        deflator:
          - type: CompoundDateTime
    # set the default
    $form-&gt;get_field('date')-&gt;default( $datetime );</code></pre><h2>DESCRIPTION</h2>
<p>For use with a HTML::FormFu::Element::Multi group of fields.</p>
<p>Sets the default values of several fields from a single DateTime value.</p>
<p>By default, expects the field names to be any of the following:</p>
<dl> 
<dt>year</dt> 
 
<dt>month</dt> 
 
<dt>day</dt> 
 
<dt>hour</dt> 
 
<dt>minute</dt> 
 
<dt>second</dt> 
 
<dt>nanosecond</dt> 
 
<dt>time_zone</dt> 

</dl> <h2>METHODS</h2> <h3>field_order</h3>
<p>Arguments: \@order</p>
<p>If your field names don't follow the convention listed above, you must provide an arrayref containing the above names, in the order they correspond with your own fields.</p>

<pre>    ---
    element:
      - type: Multi
        name: date
        elements:
          - name: m
          - name: d
          - name: y
        deflator:
          - type: CompoundDateTime
            field_order:
              - month
              - day
              - year
</pre> <h2>AUTHOR</h2>
<p>Carl Franks</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
