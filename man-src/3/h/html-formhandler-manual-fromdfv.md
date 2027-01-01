---
title: "HTML::FormHandler::Manual::FromDFV(3)"
name: "html-formhandler-manual-fromdfv"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-fromdfv/"
description: "HTML::FormHandler::Manual::FromDFV – converting from Data::FormValidator"
---

<p>HTML::FormHandler::Manual::FromDFV – converting from Data::FormValidator</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>Cheatsheet for converting from Data::FormValidator.</p><h2>DESCRIPTION</h2>
<p>Information that's useful when switching from Data::FormValidator to HTML::FormHandler. There's not a lot here yet, so if you have something to add, patches are welcome.</p>
<p>In a general way, FormHandler doesn't have nearly so many &quot;special&quot; checks as Data::FormValidator. It would be possible to implement many of them, but there hasn't been much demand for them. So far FormHandler users seem to be satisfied with the &quot;do your own checks in a Perl method&quot; solution. Because of the greater complexity of FormHandler's data model - with Repeatable arrays and nested compounds, etc - it's somewhat harder to do some of them automatically.</p> <h2>Differences/conversions</h2>
<dl> 
<dt>dependencies</dt> 
<dd>In FormHandler, 'dependency' is the equivalent of 'dependency_group', without the key names. <p>The other variations of dependencies in DFV are not implemented in FormHandler, and would normally be done in a form's 'validate' sub.</p> </dd> 
<dt>trim, filters</dt> 
<dd>A 'trim' filter is installed by default in FormHandler; it's a special version of an apply action, and can be set to a transform or Moose type. See the documentation in HTML::FormHandler::Field#trim. <p>Transforms and inflations/deflations do not change what is presented in the form unless you set the 'fif_from_value' flag on the field.</p> </dd> 
<dt>FV_length_between, FV_max_length, FV_min_length</dt> 
<dd>Use text fields with 'minlength' and 'maxlength' attributes.</dd> 
<dt>FV_eq_with</dt> 
<dd>Perform your own checks in the form 'validate' sub.  <pre>    sub validate {
        my $self = shift;
        if( $self-&gt;field('one')-&gt;value eq $self-&gt;field('two')-&gt;value ) {
        }
    }
    </pre> </dd>
</dl> <h2>Constraints</h2>
<p>The simple constraints from Data::FormValidator::Constraints can be used directly in a FormHandler form:</p>

<pre>    use Data::FormValidator::Constraints ('match_state');
    has_field 'my_state' =&gt; (
        apply =&gt; [ { check =&gt; \&amp;match_state, message =&gt; 'Invalid State' } ] );
</pre>
<dl> 
<dt>email</dt> 
<dd>Use the 'Email' field type, or use the FH Moose Type, 'email'.  <pre>     has_field 'email' =&gt; ( type =&gt; 'Email' );
     -- or --
     use HTML::FormHandler::Types ('Email');
     has_field 'email' =&gt; ( apply =&gt; [ Email ] );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
