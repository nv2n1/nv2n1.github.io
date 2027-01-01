---
title: "HTML::FormFu::Element::DateTime(3)"
name: "html-formfu-element-datetime"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-datetime/"
description: "HTML::FormFu::Element::DateTime – Date / Time combo field"
---

<p>HTML::FormFu::Element::DateTime – Date / Time combo field</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    elements:
      - type: DateTime
        name: start_datetime
        label: 'Start:'
        auto_inflate: 1</code></pre><h2>DESCRIPTION</h2>
<p>Sub-class of Date element, providing extra &quot;hour&quot; and &quot;minute&quot; Select menus.</p> <h2>METHODS</h2> <h3>hour</h3>
<p>Arguments: \%setting</p>
<p>Set values effecting the &quot;hour&quot; select menu. Known keys are:</p>
<p><i>name</i></p>
<p>Override the auto-generated name of the select menu.</p>
<p><i>default</i></p>
<p>Set the default value of the select menu</p>
<p><i>prefix</i></p>
<p>Arguments: $value</p>
<p>Arguments: \@values</p>
<p>A string or arrayref of strings to be inserted into the start of the select menu.</p>
<p>Each value is only used as the label for a select item - the value for each of these items is always the empty string ''.</p>
<p><i>prefix_loc</i></p>
<p>Arguments: $localization_key</p>
<p>Arguments: \@localization_keys</p>
<p>A localized string or arrayref of localized strings to be inserted into the start of the select menu.</p>
<p>Each value is localized and then only used as the label for a select item - the value for each of these items is always the empty string ''.</p>
<p>Use &quot;prefix_loc&quot; insted of &quot;prefix&quot;.</p> <h3>minute</h3>
<p>Arguments: \%setting</p>
<p>Set values effecting the &quot;minute&quot; select menu. Known keys are:</p>
<p><i>name</i></p>
<p>Override the auto-generated name of the select menu.</p>
<p><i>default</i></p>
<p>Set the default value of the select menu</p>
<p><i>prefix</i></p>
<p>Arguments: $value</p>
<p>Arguments: \@values</p>
<p>A string or arrayref of strings to be inserted into the start of the select menu.</p>
<p>Each value is only used as the label for a select item - the value for each of these items is always the empty string ''.</p>
<p><i>prefix_loc</i></p>
<p>Arguments: $localization_key</p>
<p>Arguments: \@localization_keys</p>
<p>A localized string or arrayref of localized strings to be inserted into the start of the select menu.</p>
<p>Each value is localized and then only used as the label for a select item - the value for each of these items is always the empty string ''.</p>
<p>Use &quot;prefix_loc&quot; insted of &quot;prefix&quot;.</p> <h3>second</h3>
<p>Arguments: \%setting</p>
<p>Set values effecting the &quot;second&quot; select menu. Known keys are:</p>
<p><i>name</i></p>
<p>Override the auto-generated name of the select menu.</p>
<p><i>default</i></p>
<p>Set the default value of the select menu</p>
<p><i>prefix</i></p>
<p>Arguments: $value</p>
<p>Arguments: \@values</p>
<p>A string or arrayref of strings to be inserted into the start of the select menu.</p>
<p>Each value is only used as the label for a select item - the value for each of these items is always the empty string ''.</p>
<p><i>prefix_loc</i></p>
<p>Arguments: $localization_key</p>
<p>Arguments: \@localization_keys</p>
<p>A localized string or arrayref of localized strings to be inserted into the start of the select menu.</p>
<p>Each value is localized and then only used as the label for a select item - the value for each of these items is always the empty string ''.</p>
<p>Use &quot;prefix_loc&quot; insted of &quot;prefix&quot;.</p> <h3>field_order</h3>
<p>Arguments: \@fields</p>
<p>Default Value: ['day', 'month', 'year', 'hour', 'minute']</p>
<p>Specify the order of the date fields in the rendered HTML.</p>
<p>If you want the &quot;second&quot; selector to display, you must set both &quot;/field_order&quot; and strftime yourself. Eg:</p>

<pre>    elements:
      type: DateTime
      name: foo
      strftime: '%d-%m-%Y %H:%M:%S'
      field_order: ['day', 'month', 'year', 'hour', 'minute', 'second']
</pre>
<p>Not all fields are required. No single field can be used more than once.</p> <h2>CAVEATS</h2>
<p>See &quot;CAVEATS&quot; in HTML::FormFu::Element::Date</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Element::Date HTML::FormFu::Role::Element::Field, HTML::FormFu::Element::Multi, HTML::FormFu::Element::Block, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
