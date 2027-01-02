---
title: "Data::FormValidator::Filters(3)"
name: "data-formvalidator-filters"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-formvalidator-filters/"
description: "Data::FormValidator::Filters – Basic set of filters available in an Data::FormValidator profile."
---

<p>Data::FormValidator::Filters – Basic set of filters available in an Data::FormValidator profile.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::FormValidator;
    %profile = (
        filters =&gt; 'trim',
        ...
    );
    my $results = Data::FormValidator-&gt;check(  \%data, \%profile );</code></pre><h2>DESCRIPTION</h2>
<p>These are the builtin filters which may be specified as a name in the <i>filters</i>, <i>field_filters</i>, and <i>field_filter_regexp_map</i> parameters of the input profile.</p>
<p>Filters are applied as the first step of validation, possibly modifying a copy of the validation before any constraints are checked.</p> <h2>RECOMMENDED USE</h2>
<p>As a long time maintainer and user of Data::FormValidator, I recommend that filters be used with caution. They are immediately modifying the input provided, so the original data is lost. The few I recommend include &quot;trim&quot;, which removes leading and trailing whitespace. I have this turned on by default by using CGI::Application::Plugin::ValidateRM. It's also generally safe to use the &quot;lc&quot; and &quot;uc&quot; filters if you need that kind of data transformation.</p>
<p>Beyond simple filters, I recommend transforming the &quot;valid&quot; hash returned from validation if further changes are needed.</p> <h2>PROCEDURAL INTERFACE</h2>
<p>You may also call these functions directly through the procedural interface by either importing them directly or importing the whole <i>:filters</i> group. For example, if you want to access the <i>trim</i> function directly, you could either do:</p>

<pre>    use Data::FormValidator::Filters (qw/filter_trim/);
    # or
    use Data::FormValidator::Filters (qw/:filters/);
    $string = filter_trim($string);
</pre>
<p>Notice that when you call filters directly, you'll need to prefix the filter name with &quot;filter_&quot;.</p> <h2>THE FILTERS</h2> <h3>FV_split</h3>
<pre>  use Data::FormValidator::Filters qw(FV_split);
  # Validate every e-mail in a comma separated list
  field_filters =&gt; {
     several_emails  =&gt; FV_split(qr/\s*,\s*/),
     # Any pattern that can be used by the 'split' builtin works.
     tab_sep_field   =&gt; FV_split('\t'),
  },
  constraint_methods =&gt; {
    several_emails =&gt; email(),
  },
</pre>
<p>With this filter, you can split a field into multiple values. The constraint for the field will then be applied to every value.</p>
<p>This filter has a different naming convention because it is a higher-order function. Rather than returning a value directly, it returns a code reference to a standard Data::FormValidator filter.</p>
<p>After successfully being validated the values will appear as an arrayref.</p> <h3>FV_replace</h3>
<pre>  use Data::FormValidator::Filters qw(FV_replace);
  field_filters =&gt; {
     first_name   =&gt; FV_replace(qr/Mark/,'Don'),
  },
</pre>
<p>FV_replace is a shorthand for writing simple find-and-replace filters. The above filter would be translated to this:</p>

<pre> sub { my $v = shift; $v =~ s/Mark/Don/; $v }
</pre>
<p>For more complex filters, just write your own.</p> <h3>trim</h3>
<p>Remove white space at the front and end of the fields.</p> <h3>strip</h3>
<p>Runs of white space are replaced by a single space.</p> <h3>digit</h3>
<p>Remove non digits characters from the input.</p> <h3>alphanum</h3>
<p>Remove non alphanumeric characters from the input.</p> <h3>integer</h3>
<p>Extract from its input a valid integer number.</p> <h3>pos_integer</h3>
<p>Extract from its input a valid positive integer number.</p>
<p>Bugs: This filter won't extract &quot;9&quot; from &quot;a9+&quot;, it will instead extract &quot;9+&quot;</p> <h3>neg_integer</h3>
<p>Extract from its input a valid negative integer number.</p>
<p>Bugs: This filter will currently filter the case of &quot;a9-&quot; to become &quot;9-&quot;, which it should leave it alone.</p> <h3>decimal</h3>
<p>Extract from its input a valid decimal number.</p>
<p>Bugs: Given &quot;1,000.23&quot;, it will currently return &quot;1.000.23&quot;</p> <h3>pos_decimal</h3>
<p>Extract from its input a valid positive decimal number.</p>
<p>Bugs: Given &quot;1,000.23&quot;, it will currently return &quot;1.000.23&quot;</p> <h3>neg_decimal</h3>
<p>Extract from its input a valid negative decimal number.</p>
<p>Bugs: Given &quot;1,000.23&quot;, it will currently return &quot;1.000.23&quot;</p> <h3>dollars</h3>
<p>Extract from its input a valid number to express dollars like currency.</p>
<p>Bugs: This filter won't currently remove trailing numbers like &quot;1.234&quot;.</p> <h3>phone</h3>
<p>Filters out characters which aren't valid for an phone number. (Only accept digits [0-9], space, comma, minus, parenthesis, period and pound [#].)</p> <h3>sql_wildcard</h3>
<p>Transforms shell glob wildcard (*) to the SQL like wildcard (%).</p> <h3>quotemeta</h3>
<p>Calls the quotemeta (quote non alphanumeric character) builtin on its input.</p> <h3>lc</h3>
<p>Calls the lc (convert to lowercase) builtin on its input.</p> <h3>uc</h3>
<p>Calls the uc (convert to uppercase) builtin on its input.</p> <h3>ucfirst</h3>
<p>Calls the ucfirst (Uppercase first letter) builtin on its input.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>o</dt> 
<dd> <pre> L&lt;Data::FormValidator&gt;
    </pre> </dd> 
<dt>o</dt> 
<dd> <pre> L&lt;Data::FormValidator::Constraints&gt;
    </pre> </dd> 
<dt>o</dt> 
<dd> <pre> L&lt;Data::FormValidator::Filters::Image&gt; - shrink incoming image uploads
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<pre> Author:  Francis J. Lacoste &lt;francis.lacoste@iNsu.COM&gt;
 Maintainer: Mark Stosberg &lt;mark@summersault.com&gt;
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999,2000 iNsu Innovations Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms as perl itself.</p>
