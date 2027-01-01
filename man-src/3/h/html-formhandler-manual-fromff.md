---
title: "HTML::FormHandler::Manual::FromFF(3)"
name: "html-formhandler-manual-fromff"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-fromff/"
description: "HTML::FormHandler::Manual::FromFF – converting from HTML::FormFu"
---

<p>HTML::FormHandler::Manual::FromFF – converting from HTML::FormFu</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>Cheatsheet for converting from HTML::FormFu.</p><h2>DESCRIPTION</h2>
<p>Information that may be useful when converting to FormHandler from FormFu.</p> <h3>Inside/Outside</h3>
<p>FormFu forms look to me like &quot;inside-out&quot; objects. The attributes and code are all set outside of the object. FormHandler forms are the opposite. Almost all attributes and settings are set *inside* the form class, although settings can be passed in on 'new' and 'process', of course. FormHandler fields are built as part of the object construction process, so you do not create or add new fields after the form instance has been constructed. There are many facilities for setting fields active/inactive or changing the various field attributes, so this is not limiting in what you can do.</p>
<p>One of the big advantages of having form fields and validations, etc, inside the object is that it makes it a lot easier to test exactly what you're using in your controllers.</p> <h3>Config files</h3>
<p>There are so many drawbacks to using config files to specify your forms that I don't see why anybody would voluntarily do it. However it takes all kinds, so if you really want to use config files, you can...mostly. There are a lot of things you can't do in config files, but FormHandler provides so many ways of doing things, that you can probably get it to work. And sometimes it's easier to update forms piecemeal, or there may be policies in place, so if you really want/need config files for building forms, see HTML::FormHandler::Foo and the test in t/form_setup/config.t.</p> <h3>Rendering</h3>
<p>You should be able to make your FormHandler forms automatically render very close to FormFu's rendering. There's an example of simple FormFu-like rendering in t/render/ff.t. Set up a base class with the necessary code, and your forms could be practically drop-in replacements from a rendering perspective.</p> <h2>Filters, Constraints, Inflators, Validators, Transformers</h2>
<p>FormHandler doesn't distinguish between these categories in the same way that FormFu does. FormHandler has inflation/deflation, validation methods, and apply actions. The distinguishing factor is mostly where it happens in the process.</p> <h3>Filters</h3>
<p>A 'trim' filter is installed by default in FormHandler; it's a special version of an apply action, and can be set to a transform or Moose type. See the documentation in HTML::FormHandler::Field#trim.</p>
<p>An HTML filter is applied by default in certain places in the rendering. You can change it with the 'render_filter' attribute. See HTML::FormHandler::Manual::Rendering#Rendering-filter.</p>
<p>You can change the form of the field's value using a number of inflation/deflation methods, or a transform, or a Moose type. See HTML::FormHandler::Manual::InflationDeflation and HTML::FormHandler::Manual::Validation.</p>
<p>Transforms and inflations/deflations do not change what is presented in the form unless you set the 'fif_from_value' flag on the field (the rough equivalent of FormFu's 'render_processed_value').</p>
<p><i>FormatNumber</i></p>
<p>Use an inflation:</p>

<pre>    has_field 'foo' =&gt; ( type =&gt; 'PosInteger', inflate_method =&gt; \&amp;format_number );
    sub format_number {
        my ( $self, $value ) = @_;
        return unformat_number( $value );
    }
</pre> <h3>Constraints</h3>
<p>A lot of these are simple regexes or functions. If they're things you're going to use often, you probably want to put them in a type library or validator class.</p>
<dl> 
<dt>AllOrNone</dt> 
<dd>Not implemented. Do this in a form 'validate' sub.</dd> 
<dt>ASCII</dt> 
<dd>A simple regex:  <pre>   has foo =&gt; ( apply =&gt; [  { check =&gt; qr/^\p{IsASCII}*\z/,
       message =&gt; 'Not a valid string' } ] );
    </pre> </dd> 
<dt>AutoSet</dt> 
<dd>Not necessary. This is done automatically by FormHandler. You'd have to go to some work to avoid it.</dd> 
<dt>Bool</dt> 
<dd>A simple regex:  <pre>    qr/^[01]?\z/
    </pre> <p>Or you can use the Boolean field.</p> </dd> 
<dt>Callback, CallbackOnce</dt> 
<dd>This is just validation done in code. Use one of the many places you can put validation in methods in FormHandler. See HTML::FormHandler::Manual::Validation.</dd> 
<dt>DateTime</dt> 
<dd>Use Date or DateTime field or make your own.</dd> 
<dt>DependOn</dt> 
<dd>Use 'dependency' attribute in the form. Or do more complicated things in the form's 'validate' sub.</dd> 
<dt>Email</dt> 
<dd>Use the 'Email' field type, or use the FH Moose Type, 'email'.  <pre>     has_field 'email' =&gt; ( type =&gt; 'Email' );
     -- or --
     use HTML::FormHandler::Types ('Email');
     has_field 'email' =&gt; ( apply =&gt; [ Email ] );
    </pre> </dd> 
<dt>Equal</dt> 
<dd>No equivalent. Perform this check in the form's 'validate' sub.</dd> 
<dt>File</dt> 
<dd>Use 'Upload' field.</dd> 
<dt>Integer</dt> 
<dd>Use 'Integer' field.</dd> 
<dt>Length, MaxLength, MinLength</dt> 
<dd>Use 'minlength' and 'maxlength' on the Text field and its subclasses.</dd> 
<dt>Range, MaxRange, MinRange</dt> 
<dd>Use 'range_start' and 'range_end'.</dd> 
<dt>MinMaxFields</dt> 
<dd>No equivalent.</dd> 
<dt>Number</dt> 
<dd>Use Moose type 'Num'.</dd> 
<dt>Printable</dt> 
<dd>Use FormHandler Moose type 'Printable'.</dd> 
<dt>reCAPTCHA</dt> 
<dd>Use Captcha field or HTML::FormHandlerX::Field::reCAPTCHA.</dd> 
<dt>Regex</dt> 
<dd>Use 'check' action with regex.</dd> 
<dt>Required</dt> 
<dd>Set 'required' flag on the field.</dd> 
<dt>Set</dt> 
<dd>Use 'check' action with arrayref of strings.</dd> 
<dt>SingleValue</dt> 
<dd>Not necessary.</dd> 
<dt>Word</dt> 
<dd>This is a simple regex:  <pre>    qr/^\w*\z/
    </pre> <p>Substitute FormHandler Moose type 'SingleWord'.</p> </dd>
</dl> <h3>Inflators</h3>
<p>Use one of the inflation/deflation methods. See HTML::FormHandler::Manual::InflationDeflation.</p> <h3>Validators</h3>
<p>See HTML::FormHandler::Manual::Validation.</p> <h3>Transformers</h3>
<p>See HTML::FormHandler::Manual::InflationDeflation and HTML::FormHandler::Manual::Validation.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
