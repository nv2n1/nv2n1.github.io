---
title: "HTML::FormFu::Role::Element::Group(3)"
name: "html-formfu-role-element-group"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-role-element-group/"
description: "HTML::FormFu::Role::Element::Group – Role for grouped form fields"
---

<p>HTML::FormFu::Role::Element::Group – Role for grouped form fields</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>Base class for HTML::FormFu::Element::Checkboxgroup, HTML::FormFu::Element::Radiogroup, and HTML::FormFu::Element::Select fields.</p> <h2>METHODS</h2> <h3>options</h3>
<p>Arguments: none</p>
<p>Arguments: \@options</p>

<pre>    ---
    elements:
      - type: Select
        name: foo
        options:
          - [ 01, January ]
          - [ 02, February ]
          - value: 03
            label: March
            attributes:
              style: highlighted
          - [ 04, April ]
</pre>
<p>If passed no arguments, it returns an arrayref of the currently set options.</p>
<p>Use to set the list of items in the select menu / radiogroup.</p>
<p>Its arguments must be an array-ref of items. Each item may be an array ref of the form &quot;[ $value, $label ]&quot; or a hash-ref of the form &quot;{ value =&gt; $value, label =&gt; $label }&quot;. Each hash-ref may also have an &quot;attributes&quot; key.</p>
<p>Passing an item containing a &quot;group&quot; key will, for Select fields, create an optgroup. And for Radiogroup fields or Checkboxgroup fields, create a sub-group of radiobuttons or checkboxes with a new &quot;span&quot; block, with the classname &quot;subgroup&quot;.</p>
<p>An example of Select optgroups:</p>

<pre>    ---
    elements:
      - type: Select
        name: foo
        options:
          - label: &quot;group 1&quot;
            group:
              - [1a, 'item 1a']
              - [1b, 'item 1b']
          - label: &quot;group 2&quot;
            group:
              - [2a, 'item 2a']
              - [2b, 'item 2b']
</pre>
<p>When using the hash-ref construct, the &quot;label_xml&quot; and &quot;label_loc&quot; variants of &quot;label&quot; are supported, as are the &quot;value_xml&quot; and &quot;value_loc&quot; variants of &quot;value&quot;, the &quot;attributes_xml&quot; variant of &quot;attributes&quot; and the &quot;label_attributes_xml&quot; variant of &quot;label_attributes&quot;.</p>
<p>&quot;container_attributes&quot; or &quot;container_attributes_xml&quot; is used by HTML::FormFu::Element::Checkboxgroup and HTML::FormFu::Element::Radiogroup for the c&lt;span&gt; surrounding each item's input and label. It is ignored by HTML::FormFu::Element::Select elements.</p>
<p>&quot;label_attributes&quot; / &quot;label_attributes_xml&quot; is used by HTML::FormFu::Element::Checkboxgroup and HTML::FormFu::Element::Radiogroup for the c&lt;label&gt; tag of each item. It is ignored by HTML::FormFu::Element::Select elements.</p> <h3>values</h3>
<p>Arguments: \@values</p>

<pre>    ---
    elements:
      - type: Radiogroup
        name: foo
        values:
          - jan
          - feb
          - mar
          - apr
</pre>
<p>A more concise alternative to &quot;options&quot;. Use to set the list of values in the select menu / radiogroup.</p>
<p>Its arguments must be an array-ref of values. The labels used are the result of ucfirst($value).</p> <h3>value_range</h3>
<p>Arguments: \@values</p>

<pre>    ---
    elements:
      - type: Select
        name: foo
        value_range:
          - &quot;&quot;
          - 1
          - 12
</pre>
<p>Similar to &quot;values&quot;, but the last 2 values are expanded to a range. Any preceding values are used literally, allowing the common empty first item in select menus.</p> <h3>empty_first</h3>
<p>If true, then a blank option will be inserted at the start of the option list (regardless of whether &quot;options&quot;, &quot;values&quot; or &quot;value_range&quot; was used to populate the options). See also &quot;empty_first_label&quot;.</p> <h3>empty_first_label</h3> <h3>empty_first_label_xml</h3> <h3>empty_first_label_loc</h3>
<p>If &quot;empty_first&quot; is true, and &quot;empty_first_label&quot; is set, this value will be used as the label for the first option - so only the first option's value will be empty.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Element::Field, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
