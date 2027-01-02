---
title: "Data::FormValidator::Results(3)"
name: "data-formvalidator-results"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-formvalidator-results/"
description: "Data::FormValidator::Results – results of form input validation."
---

<p>Data::FormValidator::Results – results of form input validation.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $results = Data::FormValidator-&gt;check(\%input_hash, \%dfv_profile);
    # Print the name of missing fields
    if ( $results-&gt;has_missing ) {
    for my $f ( $results-&gt;missing ) {
        print $f, " is missing\n";
    }
    }
    # Print the name of invalid fields
    if ( $results-&gt;has_invalid ) {
    for my $f ( $results-&gt;invalid ) {
        print $f, " is invalid: ", $results-&gt;invalid( $f ), "\n";
    }
    }
    # Print unknown fields
    if ( $results-&gt;has_unknown ) {
    for my $f ( $results-&gt;unknown ) {
        print $f, " is unknown\n";
    }
    }
    # Print valid fields
    for my $f ( $results-&gt;valid() ) {
        print $f, " =  ", $results-&gt;valid( $f ), "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object is returned by the Data::FormValidator &quot;check&quot; method. It can be queried for information about the validation results.</p> <h2><b>success()</b>;</h2>
<p>This method returns true if there were no invalid or missing fields, else it returns false.</p>
<p>As a shorthand, When the $results object is used in boolean context, it is overloaded to use the value of <b>success()</b> instead. That allows creation of a syntax like this one used in &quot;CGI::Application::Plugin::ValidateRM&quot;:</p>

<pre> my $results = $self-&gt;check_rm('form_display','_form_profile') || return $self-&gt;dfv_error_page;
</pre> <h2>valid( [[field] [, value]] );</h2>
<p>In list context with no arguments, it returns the list of fields which contain valid values:</p>

<pre> @all_valid_field_names = $r-&gt;valid;
</pre>
<p>In a scalar context with no arguments, it returns an hash reference which contains the valid fields as keys and their input as values:</p>

<pre> $all_valid_href = $r-&gt;valid;
</pre>
<p>If called with one argument in scalar context, it returns the value of that &quot;field&quot; if it contains valid data, &quot;undef&quot; otherwise. The value will be an array ref if the field had multiple values:</p>

<pre> $value = $r-&gt;valid('field');
</pre>
<p>If called with one argument in list context, it returns the values of &quot;field&quot; as an array:</p>

<pre> @values = $r-&gt;valid('field');
</pre>
<p>If called with two arguments, it sets &quot;field&quot; to &quot;value&quot; and returns &quot;value&quot;. This form is useful to alter the results from within some constraints. See the Data::FormValidator::Constraints documentation.</p>

<pre> $new_value = $r-&gt;valid('field',$new_value);
</pre> <h2><b>has_missing()</b></h2>
<p>This method returns true if the results contain missing fields.</p> <h2>missing( [field] )</h2>
<p>In list context it returns the list of fields which are missing. In a scalar context, it returns an array reference to the list of missing fields.</p>
<p>If called with an argument, it returns true if that &quot;field&quot; is missing, undef otherwise.</p> <h2><b>has_invalid()</b></h2>
<p>This method returns true if the results contain fields with invalid data.</p> <h2>invalid( [field] )</h2>
<p>In list context, it returns the list of fields which contains invalid value.</p>
<p>In a scalar context, it returns an hash reference which contains the invalid fields as keys, and references to arrays of failed constraints as values.</p>
<p>If called with an argument, it returns the reference to an array of failed constraints for &quot;field&quot;.</p> <h2><b>has_unknown()</b></h2>
<p>This method returns true if the results contain unknown fields.</p> <h2>unknown( [field] )</h2>
<p>In list context, it returns the list of fields which are unknown. In a scalar context, it returns an hash reference which contains the unknown fields and their values.</p>
<p>If called with an argument, it returns the value of that &quot;field&quot; if it is unknown, undef otherwise.</p> <h2>msgs([config parameters])</h2>
<p>This method returns a hash reference to error messages. The exact format is determined by parameters in the &quot;msgs&quot; area of the validation profile, described in the Data::FormValidator documentation.</p>
<p><b>NOTE:</b> the &quot;msgs&quot; parameter in the profile can take a code reference as a value, allowing complete control of how messages are generated. If such a code reference was provided there, it will be called here instead of the usual processing, described below. It will receive as arguments the Data::FormValidator::Results object and a hash reference of control parameters.</p>
<p>The hashref passed in should contain the same options that you can define in the validation profile. This allows you to separate the controls for message display from the rest of the profile. While validation profiles may be different for every form, you may wish to format messages the same way across many projects.</p>
<p>Controls passed into the &lt;msgs&gt; method will be applied first, followed by ones applied in the profile. This allows you to keep the controls you pass to &quot;msgs&quot; as &quot;global&quot; and override them in a specific profile if needed.</p> <h2><b>meta()</b></h2>
<p>In a few cases, a constraint may discover meta data that is useful to access later. For example, when using Data::FormValidator::Constraints::Upload, several bits of meta data are discovered about files in the process of validating. These can include &quot;bytes&quot;, &quot;width&quot;, &quot;height&quot; and &quot;extension&quot;. The &quot;meta()&quot; function is used by constraint methods to set this data. It's also used to access this data. Here are some examples.</p>

<pre> # return all field names that have meta data
 my @fields = $results-&gt;meta();
 # To retrieve all meta data for a field:
 $meta_href = $results-&gt;meta('img');
 # Access a particular piece:
 $width = $results-&gt;meta('img')-&gt;{width};
</pre>
<p>Here's how to set some meta data. This is useful to know if you are writing your own complex constraint.</p>

<pre>    $self-&gt;meta('img', {
        width  =&gt; '50',
        height =&gt; '60',
    });
</pre>
<p>This function does not currently support multi-valued fields. If it does in the future, the above syntax will still work.</p> <h2>SEE ALSO</h2>
<p>Data::FormValidator, Data::FormValidator::Filters, Data::FormValidator::Constraints, Data::FormValidator::ConstraintsFactory</p> <h2>AUTHOR</h2>
<p>Author: Francis J. Lacoste &lt;francis.lacoste@iNsu.COM&gt; Maintainer: Mark Stosberg &lt;mark@summersault.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999,2000 iNsu Innovations Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms as perl itself.</p>
