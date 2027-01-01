---
title: "HTML::FormFu::Filter::ForceListValue(3)"
name: "html-formfu-filter-forcelistvalue"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-filter-forcelistvalue/"
description: "HTML::FormFu::Filter::ForceListValue – convert a single value into a 1-item-list"
---

<p>HTML::FormFu::Filter::ForceListValue – convert a single value into a 1-item-list</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    element:
      - type: Repeatable
        increment_field_names: 0
        elements:
          - name: foo
            render_processed_value: 1
            filter:
              - ForceListValue</code></pre><h2>DESCRIPTION</h2>
<p>Causes a single submitted value to be changed to a list containing 1 item.</p>
<p>Solves an uncommon problem with a Repeatable block with increment_field_names disabled, when manually increasing the repeat count after the form was submitted with only a single value for each of the Repeatable's fields.</p>
<p>If these circumstances, when rendered, every repeated field would have the initially-submitted value as its default.</p>
<p>Using this filter, and setting render_processed_value to &quot;true&quot; will ensure that only the first repetition of each field will have the submitted value as its default; all subsequent repetitions will have no default value.</p> <h2>AUTHOR</h2>
<p>Carl Franks</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
