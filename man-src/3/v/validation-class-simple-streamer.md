---
title: "Validation::Class::Simple::Streamer(3)"
name: "validation-class-simple-streamer"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-simple-streamer/"
description: "Validation::Class::Simple::Streamer – Simple Streaming Data Validation"
---

<p>Validation::Class::Simple::Streamer – Simple Streaming Data Validation</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple::Streamer;
    my $params = {
        credit_card   =&gt; '0000000000000000',
        email_address =&gt; 'root@localhost',
    };
    my $rules = Validation::Class::Simple::Streamer-&gt;new(params =&gt; $params);
    # the point here is expressiveness
    # directive methods auto-validate in boolean context !!!
    if (not $rules-&gt;check('credit_card')-&gt;creditcard(['visa', 'mastercard'])) {
        # credit card is invalid visa/mastercard
        warn $rules-&gt;errors_to_string;
    }
    if (not $rules-&gt;check('email_address')-&gt;min_length(3)-&gt;email) {
        # email address is invalid
        warn $rules-&gt;errors_to_string;
    }
    # prepare password for validation
    $rules-&gt;check('password');
    die "Password is not valid"
        unless $rules-&gt;min_symbols(1) &amp;&amp; $rules-&gt;matches('password2');
    # are you of legal age?
    if ($rules-&gt;check('member_years_of_age')-&gt;between('18-75')) {
        # access to explicit content approved
    }
    # get all fields with errors
    my $fields = $rules-&gt;error_fields;
    # warn with errors if any
    warn $rules-&gt;errors_to_string unless $rules-&gt;validate;</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Simple::Streamer is a simple streaming validation module that makes data validation fun. Target parameters and attach matching fields and directives to them by chaining together methods which represent Validation::Class directives. This module is built around the powerful Validation::Class data validation framework via Validation::Class::Simple. This module is a sub-class of and derived from the Validation::Class::Simple class.</p> <h2>RATIONALE</h2>
<p>If you are new to Validation::Class, or would like more information on the underpinnings of this library and how it views and approaches data validation, please review Validation::Class::Whitepaper. Please review the &quot;GUIDED-TOUR&quot; in Validation::Class::Cookbook for a detailed step-by-step look into how Validation::Class works.</p> <h2>METHODS</h2> <h3>check</h3>
<p>The check method specifies the parameter to be affected by directive methods if/when called.</p>

<pre>    $self = $self-&gt;check('email_address'); # focus on email_address
    $self-&gt;required;        # apply the Required directive to email_address
    $self-&gt;min_symbols(1);  # apply the MinSymbols directive to email_address
    $self-&gt;min_length(5);   # apply the MinLength directive to email_address
</pre> <h3>clear</h3>
<p>The clear method resets the validation queue and declared fields but leaves the declared parameters in-tact, almost like the object state post-instantiation.</p>

<pre>    $self-&gt;clear;
</pre> <h3>messages</h3>
<p>The messages method returns any registered errors as a concatenated string using the &quot;errors_to_string&quot; in Validation::Class::Prototype method and accepts the same parameters.</p>

<pre>    print $self-&gt;messages;
</pre> <h3>validate</h3>
<p>The validate method uses the validator to perform data validation based on the series and sequence of commands issued previously. This method is called implicitly whenever the object is used in boolean context, e.g. in a conditional.</p>

<pre>    $true = $self-&gt;validate;
</pre> <h2>PROXY METHODS</h2>
<p>Each instance of Validation::Class::Simple::Streamer is injected with a few proxy methods which are basically aliases to the corresponding prototype class methods, however it is possible to access the prototype directly using the proto/prototype methods.</p> <h3>class</h3>
<pre>    $self-&gt;class;
</pre>
<p>See &quot;class&quot; in Validation::Class::Prototype for full documentation.</p> <h3>clear_queue</h3>
<pre>    $self-&gt;clear_queue;
</pre>
<p>See &quot;clear_queue&quot; in Validation::Class::Prototype for full documentation.</p> <h3>error_count</h3>
<pre>    $self-&gt;error_count;
</pre>
<p>See &quot;error_count&quot; in Validation::Class::Prototype for full documentation.</p> <h3>error_fields</h3>
<pre>    $self-&gt;error_fields;
</pre>
<p>See &quot;error_fields&quot; in Validation::Class::Prototype for full documentation.</p> <h3>errors</h3>
<pre>    $self-&gt;errors;
</pre>
<p>See &quot;errors&quot; in Validation::Class::Prototype for full documentation.</p> <h3>errors_to_string</h3>
<pre>    $self-&gt;errors_to_string;
</pre>
<p>See &quot;errors_to_string&quot; in Validation::Class::Prototype for full documentation.</p> <h3>get_errors</h3>
<pre>    $self-&gt;get_errors;
</pre>
<p>See &quot;get_errors&quot; in Validation::Class::Prototype for full documentation.</p> <h3>get_fields</h3>
<pre>    $self-&gt;get_fields;
</pre>
<p>See &quot;get_fields&quot; in Validation::Class::Prototype for full documentation.</p> <h3>get_hash</h3>
<pre>    $self-&gt;get_hash;
</pre>
<p>See &quot;get_hash&quot; in Validation::Class::Prototype for full documentation.</p> <h3>get_params</h3>
<pre>    $self-&gt;get_params;
</pre>
<p>See &quot;get_params&quot; in Validation::Class::Prototype for full documentation.</p> <h3>get_values</h3>
<pre>    $self-&gt;get_values;
</pre>
<p>See &quot;get_values&quot; in Validation::Class::Prototype for full documentation.</p> <h3>fields</h3>
<pre>    $self-&gt;fields;
</pre>
<p>See &quot;fields&quot; in Validation::Class::Prototype for full documentation.</p> <h3>filtering</h3>
<pre>    $self-&gt;filtering;
</pre>
<p>See &quot;filtering&quot; in Validation::Class::Prototype for full documentation.</p> <h3>ignore_failure</h3>
<pre>    $self-&gt;ignore_failure;
</pre>
<p>See &quot;ignore_failure&quot; in Validation::Class::Prototype for full documentation.</p> <h3>ignore_unknown</h3>
<pre>    $self-&gt;ignore_unknown;
</pre>
<p>See &quot;ignore_unknown&quot; in Validation::Class::Prototype for full documentation.</p> <h3>is_valid</h3>
<pre>    $self-&gt;is_valid;
</pre>
<p>See &quot;is_valid&quot; in Validation::Class::Prototype for full documentation.</p> <h3>param</h3>
<pre>    $self-&gt;param;
</pre>
<p>See &quot;param&quot; in Validation::Class::Prototype for full documentation.</p> <h3>params</h3>
<pre>    $self-&gt;params;
</pre>
<p>See &quot;params&quot; in Validation::Class::Prototype for full documentation.</p> <h3>plugin</h3>
<pre>    $self-&gt;plugin;
</pre>
<p>See &quot;plugin&quot; in Validation::Class::Prototype for full documentation.</p> <h3>queue</h3>
<pre>    $self-&gt;queue;
</pre>
<p>See &quot;queue&quot; in Validation::Class::Prototype for full documentation.</p> <h3>report_failure</h3>
<pre>    $self-&gt;report_failure;
</pre>
<p>See &quot;report_failure&quot; in Validation::Class::Prototype for full documentation.</p> <h3>report_unknown</h3>
<pre>    $self-&gt;report_unknown;
</pre>
<p>See &quot;report_unknown&quot; in Validation::Class::Prototype for full documentation.</p> <h3>reset_errors</h3>
<pre>    $self-&gt;reset_errors;
</pre>
<p>See &quot;reset_errors&quot; in Validation::Class::Prototype for full documentation.</p> <h3>reset_fields</h3>
<pre>    $self-&gt;reset_fields;
</pre>
<p>See &quot;reset_fields&quot; in Validation::Class::Prototype for full documentation.</p> <h3>reset_params</h3>
<pre>    $self-&gt;reset_params;
</pre>
<p>See &quot;reset_params&quot; in Validation::Class::Prototype for full documentation.</p> <h3>set_errors</h3>
<pre>    $self-&gt;set_errors;
</pre>
<p>See &quot;set_errors&quot; in Validation::Class::Prototype for full documentation.</p> <h3>set_fields</h3>
<pre>    $self-&gt;set_fields;
</pre>
<p>See &quot;set_fields&quot; in Validation::Class::Prototype for full documentation.</p> <h3>set_params</h3>
<pre>    $self-&gt;set_params;
</pre>
<p>See &quot;set_params&quot; in Validation::Class::Prototype for full documentation.</p> <h3>set_method</h3>
<pre>    $self-&gt;set_method;
</pre>
<p>See &quot;set_method&quot; in Validation::Class::Prototype for full documentation.</p> <h3>stash</h3>
<pre>    $self-&gt;stash;
</pre>
<p>See &quot;stash&quot; in Validation::Class::Prototype for full documentation.</p> <h3>validate</h3>
<pre>    $self-&gt;validate;
</pre>
<p>See &quot;validate&quot; in Validation::Class::Prototype for full documentation.</p> <h3>validate_method</h3>
<pre>    $self-&gt;validate_method;
</pre>
<p>See &quot;validate_method&quot; in Validation::Class::Prototype for full documentation.</p> <h3>validate_profile</h3>
<pre>    $self-&gt;validate_profile;
</pre>
<p>See &quot;validate_profile&quot; in Validation::Class::Prototype for full documentation.</p> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
