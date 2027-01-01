---
title: "HTML::FormFu::Element::Date(3)"
name: "html-formfu-element-date"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-date/"
description: "HTML::FormFu::Element::Date – 3 select menu multi-field"
---

<p>HTML::FormFu::Element::Date – 3 select menu multi-field</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    elements:
      - type: Date
        name: birthdate
        label: 'Birthdate:'
        day:
          prefix: "- Day -"
        month:
          prefix: "- Month -"
        year:
          prefix: "- Year -"
          less: 70
          plus: 0
        auto_inflate: 1</code></pre><h2>DESCRIPTION</h2>
<p>Creates a multi element containing 3 select menus for the day, month and year.</p>
<p>A date element named &quot;foo&quot; would result in 3 select menus with the names &quot;foo_day&quot;, &quot;foo_month&quot; and &quot;foo_year&quot;. The names can instead be overridden by the &quot;name&quot; value in &quot;day&quot;, &quot;month&quot; and &quot;year&quot;.</p>
<p>This element automatically merges the input parameters from the select menu into a single date parameter (and doesn't delete the individual menu's parameters).</p> <h2>METHODS</h2> <h3>default</h3>
<p>Arguments: DateTime object</p>
<p>Arguments: $date_string</p>
<p>Accepts either a DateTime object, or a string containing a date, matching the &quot;strftime&quot; format. Overwrites any default value set in &quot;day&quot;, &quot;month&quot; or &quot;year&quot;.</p> <h3>default_natural</h3>
<p>Arguments: $date_string</p>

<pre>    - type: Date
      default_natural: 'today'
</pre>
<p>Accepts a date/time string suitable for passing to &quot;parse_datetime&quot; in DateTime::Format::Natural.</p> <h3>default_datetime_args</h3>
<pre>    - type: Date
      default_natural: 'today'
      default_datetime_args:
        set_time_zone: 'Europe/London'
</pre>
<p>Accepts a hashref of method-names / values that will be called on the &quot;default&quot; DateTime object, before the select fields' values are set from it.</p> <h3>strftime</h3>
<p>Default Value: &quot;%d-%m-%Y&quot;</p>
<p>The format of the date as returned by &quot;params&quot; in HTML::FormFu, if &quot;auto_inflate&quot; is not set.</p>
<p>If &quot;auto_inflate&quot; is used, this is still the format that the parameter will be in prior to the DateTime inflator being run; which is what any Filters and Constraints will receive.</p> <h3>day</h3>
<p>Arguments: \%setting</p>
<p>Set values effecting the &quot;day&quot; select menu. Known keys are:</p>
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
<p>Use &quot;prefix_loc&quot; insted of &quot;prefix&quot;.</p> <h3>month</h3>
<p>Arguments: \%setting</p>
<p>Set values effecting the &quot;month&quot; select menu. Known keys are:</p>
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
<p>Use &quot;prefix_loc&quot; insted of &quot;prefix&quot;.</p>
<p><i>names</i></p>
<p>Arguments: \@months</p>
<p>A list of month names used for the month menu.</p>
<p>If not set, the list of month names is obtained from DateTime::Locale using the locale set in &quot;languages&quot; in HTML::FormFu.</p>
<p><i>short_names</i></p>
<p>Argument: bool</p>
<p>If true (and &quot;months&quot; is not set) the list of abbreviated month names is obtained from DateTime::Locale using the locale set in &quot;languages&quot; in HTML::FormFu.</p> <h3>year</h3>
<p>Arguments: \%setting</p>
<p>Set values effecting the &quot;year&quot; select menu. Known keys are:</p>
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
<p>Use &quot;prefix_loc&quot; insted of &quot;prefix&quot;.</p>
<p><i>list</i></p>
<p>Arguments: \@years</p>
<p>A list of years used for the year menu.</p>
<p>If this is set, &quot;reference&quot;, &quot;less&quot; and &quot;plus&quot; are ignored.</p>
<p><i>reference</i></p>
<p>Arguments: $year</p>
<p>Default Value: the current year, calculated from <b>time()</b></p>
<p>If &quot;list&quot; is not set, the list is created from the range of &quot;reference - year_less&quot; to &quot;reference + year_plus&quot;.</p>
<p><i>less</i></p>
<p>Arguments: $count</p>
<p>Default Value: 0</p>
<p><i>plus</i></p>
<p>Arguments: $count</p>
<p>Default Value: 10</p>
<p><i>reverse</i></p>
<p>Arguments: bool</p>
<p>Default Value: 0</p>
<p>If true, the list of years is listed in reverse (decreasing) order.</p> <h3>field_order</h3>
<p>Arguments: \@fields</p>
<p>Default Value: ['day', 'month', 'year']</p>
<p>Specify the order of the date fields in the rendered HTML.</p>
<p>Not all 3 fields are required. No single field can be used more than once.</p> <h3>auto_inflate</h3>
<p>If true, a DateTime Inflator will automatically be added to the element, and it will be given a formatter so that stringification will result in the format specified in &quot;strftime&quot;.</p>
<p>If you require the DateTime Inflator to have a different stringification format to the format used internally by your Filters and Constraints, then you must explicitly add your own DateTime Inflator, rather than using &quot;auto_inflate&quot;.</p> <h2>CAVEATS</h2>
<p>Although this element inherits from HTML::FormFu::Element::Block, its behaviour for the methods filter/filters, constraint/constraints, inflator/inflators, validator/validators and transformer/transformers is more like that of a field element, meaning all processors are added directly to the date element, not to its select-menu child elements.</p>
<p>This element's get_elements and get_all_elements are inherited from HTML::FormFu::Element::Block, and so have the same behaviour. However, it overrides the &quot;get_fields|HTML::FormFu/get_fields&quot; method, such that it returns both itself and its child elements.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Element::Field, HTML::FormFu::Element::Multi, HTML::FormFu::Element::Block, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
