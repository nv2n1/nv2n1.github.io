---
title: "HTML::FormHandler::Manual::InflationDeflation(3)"
name: "html-formhandler-manual-inflationdeflation"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-inflationdeflation/"
description: "HTML::FormHandler::Manual::InflationDeflation – inflation and deflation of field values"
---

<p>HTML::FormHandler::Manual::InflationDeflation – inflation and deflation of field values</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>How to inflate and deflate field values.</p><h3>DESCRIPTION</h3><p>When working with the various ways that data can be transformed, in and out, the meaning of the terms 'inflate' and 'deflate' starts to feel kind of slippery. The one constant is that values presented in an HTML form must be in a string format, or presented with select elements or checkboxes.</p><p>There are two general types of inflation/deflation provided by FormHandler. The first, 'standard' type inflates values in order to validate them, and deflates them in order to present them in string format via HTML. The other ('DB') type takes values provided by defaults (usually a DB row, or item, but could also be a field default or an init_object) and munges the values coming in and changes them back going out.</p><h3>Standard inflation/deflation</h3><p>The standard type of inflation/deflation is implemented by using some of the following options for inflation:</p><pre><code>    inflate_method
    transform (using 'apply')</code></pre><p>..and the following options for deflation:</p><pre><code>    deflate_method
    deflation (field attribute)</code></pre><p>When validation starts, the param input will be inflated by the inflate method, allowing validation to be performed on the inflated object.</p><p>When the 'fif' fill-in-form value is returned for HTML generation, the deflation is used to flatten the object, usually into a string format.</p><h3>DB inflation/deflation</h3><p>The 'DB' type of inflation/deflation uses 'inflate_default_method' for inflation, and 'deflate_value_method' for deflation. Deflation could also be handled by changing the value in one of the various validation methods.</p><p>This type of inflation/deflation is, logically, just a different way of providing data munging around the defaults (item/init_object/default) and 'value' output. The same effect could be achieved by performing a transformation outside of FormHandler - if you were handling the database updates yourself. Since the DBIC model enables automatic database updates, this kind of inflation/deflation makes that easier.</p><p>One circumstance in which this type of inflation/deflation is useful is when there's a single field in the database row object which you want to expand into a compound field in the form.</p><h3>Attributes used in deflation/inflation</h3><p>Inflation methods</p><p>The field 'input' comes from the params that are passed in from the submission of the form, so the input will always be in string format if it comes from an HTTP request. It's also possible to pass in params in other formats, of course. Or the params could be pre-processed before passing in to FormHandler.</p><p>You should not normally be changing the 'input' attribute of a field. If you want the changed field value to be used when re-presenting the form, such as when you're adopting a standard format for the field, you should set "fif_from_value =&gt; 1".</p><p>There are three options for standard inflation, or transforming the field's 'input' to the field's 'value':</p><dl> 
<dt>inflate_method</dt> 
<dd>Provide a method on the field which inflates the field 'input' (from params):  <pre>   has_field 'futility' =&gt; ( inflate_method =&gt; \&amp;inflate_field );
   sub inflate_field {
       my ( $self, $value ) = @_;
       ....
       return $value;
   }
    </pre> </dd> 
<dt>transform</dt> 
<dd>In a sequence of 'apply' actions, changes the format of the 'value' that is being validated. This might be useful if there are some validations that work on one format of the value, and some that work on another.</dd> 
<dt>set the value in validation methods</dt> 
<dd>In a validate method, you can change the format of the value, with $field-&gt;value(...);</dd>
</dl><p>Deflation methods</p><dl> 
<dt>deflate_method</dt> 
<dd>Most general purpose deflation method. Provide a coderef which is a method on the field:  <pre>   has_field =&gt; 'foo' =&gt; ( deflate_method =&gt; \&amp;deflate_foo );
   sub deflate_foo {
       my ( $self, $value ) = @_;  # $self is the 'foo' field
       &lt;perform conversion&gt;
       return $value;
   }
    </pre> </dd> 
<dt>deflation</dt> 
<dd>This is a coderef that performs deflation.  <pre>   has_field =&gt; 'bar' =&gt; ( deflation =&gt; sub { shift $value; ... return $value } );
    </pre> </dd> 
<dt>set the value in validation methods</dt> 
<dd>Just like for inflation, you can change the value in a validation method; however, it won't be used for fill-in-form unless you set the 'fif_from_value' flag to true.</dd>
</dl><p>fif_from_value</p><p>Normally the fill-in-form value will be the param value that was submitted. If you want to change the format of the input when re-presenting the form, you can set 'fif_from_value'.</p><p>deflate_to</p><p>Earlier versions of FormHandler provided a 'deflate_to' attribute which allowed the deflation methods to be used for multiple, confusing purposes. This flag has been removed, since it made the process hard to understand and was mixing apples and oranges. The new inflation/deflation methods can handle all of the previous situations.</p><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
