---
title: "HTML::FormFu::Element::ComboBox(3)"
name: "html-formfu-element-combobox"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-combobox/"
description: "HTML::FormFu::Element::ComboBox – Select / Text hybrid"
---

<p>HTML::FormFu::Element::ComboBox – Select / Text hybrid</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    elements:
      - type: ComboBox
        name: answer
        label: 'Select yes or no, or write an alternative:'
        values:
          - yes
          - no</code></pre><h2>DESCRIPTION</h2>
<p>Creates a multi element containing a Select field and a Text field.</p>
<p>A ComboBox element named &quot;foo&quot; would result in a Select menu named &quot;foo_select&quot; and a Text field named &quot;foo_text&quot;. The names can instead be overridden by the &quot;name&quot; value in &quot;select&quot; and &quot;text&quot;.</p>
<p>If a value is submitted for the Text field, this will be used in preference to any submitted value for the Select menu.</p>
<p>You can access the submitted value by using the ComboBox's name:</p>

<pre>    my $value = $form-&gt;param_value('foo');
</pre> <h2>METHODS</h2> <h3>default</h3>
<p>If the value matches one of the Select menu's options, that options will be selected. Otherwise, the Text field will use the value as its default.</p> <h3>options</h3>
<p>See &quot;options&quot; in HTML::FormFu::Role::Element::Group for details.</p> <h3>values</h3>
<p>See &quot;values&quot; in HTML::FormFu::Role::Element::Group for details.</p> <h3>value_range</h3>
<p>See &quot;value_range&quot; in HTML::FormFu::Role::Element::Group for details.</p> <h3>empty_first</h3>
<p>See &quot;empty_first&quot; in HTML::FormFu::Role::Element::Group for details.</p> <h3>empty_first_label</h3>
<p>See &quot;empty_first_label&quot; in HTML::FormFu::Role::Element::Group for details.</p> <h3>select</h3>
<p>Arguments: \%setting</p>
<p>Set values effecting the Select menu. Known keys are:</p>
<p><i>name</i></p>
<p>Override the auto-generated name of the select menu.</p> <h3>text</h3>
<p>Arguments: \%setting</p>
<p>Set values effecting the Text field. Known keys are:</p>
<p><i>name</i></p>
<p>Override the auto-generated name of the select menu.</p> <h2>CAVEATS</h2>
<p>Although this element inherits from HTML::FormFu::Element::Block, its behaviour for the methods filter/filters, constraint/constraints, inflator/inflators, validator/validators and transformer/transformers is more like that of a field element, meaning all processors are added directly to the date element, not to its child elements.</p>
<p>This element's get_elements and get_all_elements are inherited from HTML::FormFu::Element::Block, and so have the same behaviour. However, it overrides the &quot;get_fields|HTML::FormFu/get_fields&quot; method, such that it returns both itself and its child elements.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Element::Multi, HTML::FormFu::Element::Block, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
