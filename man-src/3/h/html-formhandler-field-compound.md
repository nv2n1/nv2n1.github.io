---
title: "HTML::FormHandler::Field::Compound(3)"
name: "html-formhandler-field-compound"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-compound/"
description: "HTML::FormHandler::Field::Compound – field consisting of subfields"
---

<p>HTML::FormHandler::Field::Compound – field consisting of subfields</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>This field class is designed as the base (parent) class for fields with multiple subfields. Examples are HTML::FormHandler::Field::DateTime and HTML::FormHandler::Field::Duration.</p><p>A compound parent class requires the use of sub-fields prepended with the parent class name plus a dot</p><pre><code>   has_field 'birthdate' =&gt; ( type =&gt; 'DateTime' );
   has_field 'birthdate.year' =&gt; ( type =&gt; 'Year' );
   has_field 'birthdate.month' =&gt; ( type =&gt; 'Month' );
   has_field 'birthdate.day' =&gt; ( type =&gt; 'MonthDay');</code></pre><p>If all validation is performed in the parent class so that no validation is necessary in the child classes, then the field class 'Nested' may be used.</p><p>The array of subfields is available in the 'fields' array in the compound field:</p><pre><code>   $form-&gt;field('birthdate')-&gt;fields</code></pre><p>Error messages will be available in the field on which the error occurred. You can access 'error_fields' on the form or on Compound fields (and subclasses, like Repeatable).</p><p>The process method of this field runs the process methods on the child fields and then builds a hash of these fields values. This hash is available for further processing by "actions" in HTML::FormHandler::Field and the validate method.</p><h3>widget</h3><p>Widget type is 'compound'</p><h3>build_update_subfields</h3><p>You can set 'defaults' or other settings in a 'build_update_subfields' method, which contains attribute settings that will be merged with field definitions when the fields are built. Use the 'by_flag' key with 'repeatable', 'compound', and 'contains' subkeys, or use the 'all' key for settings which apply to all subfields in the compound field.</p><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
