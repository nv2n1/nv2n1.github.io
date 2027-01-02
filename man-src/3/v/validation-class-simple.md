---
title: "Validation::Class::Simple(3)"
name: "validation-class-simple"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-simple/"
description: "Validation::Class::Simple – Simple Ad-Hoc Data Validation"
---

<p>Validation::Class::Simple – Simple Ad-Hoc Data Validation</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $params = {
        name  =&gt; 'Root',
        email =&gt; 'root@localhost',
        pass  =&gt; 's3cret',
        pass2 =&gt; 's2cret'
    };
    # define object specific rules
    my $rules = Validation::Class::Simple-&gt;new(
        # define fields on-the-fly
        fields =&gt; {
            name  =&gt; { required =&gt; 1 },
            email =&gt; { required =&gt; 1 },
            pass  =&gt; { required =&gt; 1 },
            pass2 =&gt; { required =&gt; 1, matches =&gt; 'pass' },
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($params);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
        warn $rules-&gt;errors_to_string;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Simple is a simple validation module built around the powerful Validation::Class data validation framework.</p>
<p>This module is merely a blank canvas, a clean validation class derived from Validation::Class which has not been pre-configured (e.g. configured via keywords, etc).</p>
<p>It can be useful in an environment where you wouldn't care to create a validation class and instead would simply like to pass rules to a validation engine in an ad-hoc fashion.</p> <h2>QUICKSTART</h2>
<p>If you are looking for a data validation module with an even lower learning curve built using the same tenets and principles as Validation::Class which is as simple and even lazier than this module, please review the documentation for Validation::Class::Simple::Streamer. Please review the &quot;GUIDED-TOUR&quot; in Validation::Class::Cookbook for a detailed step-by-step look into how Validation::Class works.</p> <h2>RATIONALE</h2>
<p>If you are new to Validation::Class, or would like more information on the underpinnings of this library and how it views and approaches data validation, please review Validation::Class::Whitepaper.</p> <h2>PROXY METHODS</h2>
<p>Each instance of Validation::Class::Simple is associated with a prototype class which provides the data validation engine and keeps the class namespace free from pollution and collisions, please see Validation::Class::Prototype for more information on specific methods and attributes.</p>
<p>Validation::Class::Simple is injected with a few proxy methods which are basically aliases to the corresponding prototype (engine) class methods, however it is possible to access the prototype directly using the proto/prototype methods.</p> <h3>class</h3>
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
<p>See &quot;validate&quot; in Validation::Class::Prototype for full documentation.</p> <h3>validate_document</h3>
<pre>    $self-&gt;validate_document;
</pre>
<p>See &quot;validate_document&quot; in Validation::Class::Prototype for full documentation.</p> <h3>validate_method</h3>
<pre>    $self-&gt;validate_method;
</pre>
<p>See &quot;validate_method&quot; in Validation::Class::Prototype for full documentation.</p> <h3>validate_profile</h3>
<pre>    $self-&gt;validate_profile;
</pre>
<p>See &quot;validate_profile&quot; in Validation::Class::Prototype for full documentation.</p> <h2>EXTENSIBILITY</h2>
<p>Validation::Class does NOT provide method modifiers but can be easily extended with Class::Method::Modifiers.</p> <h3>before</h3>
<pre>    before foo =&gt; sub { ... };
</pre>
<p>See &quot;before method(s) =&gt; sub { ... }&quot; in Class::Method::Modifiers for full documentation.</p> <h3>around</h3>
<pre>    around foo =&gt; sub { ... };
</pre>
<p>See &quot;around method(s) =&gt; sub { ... }&quot; in Class::Method::Modifiers for full documentation.</p> <h3>after</h3>
<pre>    after foo =&gt; sub { ... };
</pre>
<p>See &quot;after method(s) =&gt; sub { ... }&quot; in Class::Method::Modifiers for full documentation.</p> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
