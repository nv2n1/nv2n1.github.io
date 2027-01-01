---
title: "HTML::FormFu::Inflator::CompoundDateTime(3)"
name: "html-formfu-inflator-compounddatetime"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-inflator-compounddatetime/"
description: "HTML::FormFu::Inflator::CompoundDateTime – CompoundDateTime inflator"
---

<p>HTML::FormFu::Inflator::CompoundDateTime – CompoundDateTime inflator</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    element:
      - type: Multi
        name: date
        elements:
          - name: day
          - name: month
          - name: year
        inflator:
          - type: CompoundDateTime
    # get the submitted value as a DateTime object
    my $date = $form-&gt;param_value('date');</code></pre><h2>DESCRIPTION</h2>
<p>For use with a HTML::FormFu::Element::Multi group of fields.</p>
<p>Changes the input from several fields into a single DateTime value.</p>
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
<p>If your field names doesn't follow the convention listed above, you must provide an arrayref containing the above names, in the order they correspond with your own fields.</p>

<pre>    ---
    element:
      - type: Multi
        name: date
        elements:
          - name: m
          - name: d
          - name: y
        inflator:
          - type: CompoundDateTime
            field_order:
              - month
              - day
              - year
</pre> <h3>strptime</h3>
<p>Arguments: \%args</p>
<p>Arguments: $string</p>
<p>Optional. Define the format that should be used if the DateTime object is stringified.</p>
<p>Accepts a hashref of arguments to be passed to &quot;new&quot; in DateTime::Format::Strptime. Alternatively, accepts a single string argument, suitable for passing to &quot;DateTime::Format::Strptime-&gt;new( pattern =&gt; $string )&quot;.</p>

<pre>    ---
    inflator:
      - type: CompoundDateTime
        strptime:
          pattern: '%d-%b-%Y'
          locale: de
    ---
    inflator:
      - type: CompoundDateTime
        strptime: '%d-%m-%Y'
</pre> <h2>AUTHOR</h2>
<p>Carl Franks</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
