---
title: "HTML::FormHandler::Field::Repeatable(3)"
name: "html-formhandler-field-repeatable"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-repeatable/"
description: "HTML::FormHandler::Field::Repeatable – repeatable (array) field"
---

<p>HTML::FormHandler::Field::Repeatable – repeatable (array) field</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>In a form, for an array of hashrefs, equivalent to a 'has_many' database relationship.</p><pre><code>  has_field 'addresses' =&gt; ( type =&gt; 'Repeatable' );
  has_field 'addresses.address_id' =&gt; ( type =&gt; 'PrimaryKey' );
  has_field 'addresses.street';
  has_field 'addresses.city';
  has_field 'addresses.state';</code></pre><p>In a form, for an array of single fields (not directly equivalent to a database relationship) use the 'contains' pseudo field name:</p><pre><code>  has_field 'tags' =&gt; ( type =&gt; 'Repeatable' );
  has_field 'tags.contains' =&gt; ( type =&gt; 'Text',
       apply =&gt; [ { check =&gt; ['perl', 'programming', 'linux', 'internet'],
                    message =&gt; 'Not a valid tag' } ]
  );</code></pre><p>or use 'contains' with single fields which are compound fields:</p><pre><code>  has_field 'addresses' =&gt; ( type =&gt; 'Repeatable' );
  has_field 'addresses.contains' =&gt; ( type =&gt; '+MyAddress' );
If the MyAddress field contains fields 'address_id', 'street', 'city', and 'state', then this syntax is functionally equivalent to the first method where the fields are declared with dots ('addresses.city');</code></pre><p>You can pass attributes to the 'contains' field by supplying an 'init_contains' hashref.</p><pre><code>    has_field 'addresses' =&gt; ( type =&gt; 'Repeatable,
       init_contains =&gt; { wrapper_attr =&gt; { class =&gt; ['hfh', 'repinst'] } },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This class represents an array. It can either be an array of hashrefs (compound fields) or an array of single fields.</p>
<p>The 'contains' keyword is used for elements that do not have names because they are not hash elements.</p>
<p>This field node will build arrays of fields from the parameters or an initial object, or empty fields for an empty form.</p>
<p>The name of the element fields will be an array index, starting with 0. Therefore the first array element can be accessed with:</p>

<pre>   $form-&gt;field('tags')-&gt;field('0')
   $form-&gt;field('addresses')-&gt;field('0')-&gt;field('city')
</pre>
<p>or using the shortcut form:</p>

<pre>   $form-&gt;field('tags.0')
   $form-&gt;field('addresses.0.city')
</pre>
<p>The array of elements will be in &quot;$form-&gt;field('addresses')-&gt;fields&quot;. The subfields of the elements will be in a fields array in each element.</p>

<pre>   foreach my $element ( $form-&gt;field('addresses')-&gt;fields )
   {
      foreach my $field ( $element-&gt;fields )
      {
         # do something
      }
   }
</pre>
<p>Every field that has a 'fields' array will also have an 'error_fields' array containing references to the fields that contain errors.</p> <h3>Complications</h3>
<p>When new elements are created by a Repeatable field in a database form an attempt is made to re-load the Repeatable field from the database, because otherwise the repeatable elements will not have primary keys. Although this works, if you have included other fields in your repeatable elements that do *not* come from the database, the defaults/values must be able to be loaded in a way that works when the form is initialized from the database item. This is only an issue if you re-present the form after the database update succeeds.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>index</dt> 
<dd>This attribute contains the next index number available to create an additional array element.</dd> 
<dt>init_contains</dt> 
<dd>When the Repeatable is repeated, this hashref will be used to initialise each instance. It can contain any of the same attributes you would normally give to &quot;has_field&quot; in HTML::FormHandler, except &quot;type&quot;, for obvious reasons.  <pre>    has_field 'addresses' =&gt; (
        type =&gt; 'Repeatable',
        init_contains =&gt; {
            wrapper_attr =&gt; {
                rel =&gt; 'address'
            },
            wrapper_class =&gt; [ 'row' ]
        }
    );
    </pre> <p>Note that providing a &quot;wrapper_class&quot; to this hashref will override the default &quot;hfh-repinst&quot; class on these instances.</p> </dd> 
<dt>num_when_empty</dt> 
<dd>This attribute (default 1) indicates how many empty fields to present in an empty form which hasn't been filled from parameters or database rows.</dd> 
<dt>num_extra</dt> 
<dd>When the field results are built from an existing object (item or init_object) an additional number of repeatable elements will be created equal to this number. Default is 0.</dd> 
<dt>add_extra</dt> 
<dd>When a form is submitted and the field results are built from the input parameters, it's not clear when or if an additional repeatable element might be wanted. The method 'add_extra' will add an empty repeatable element.  <pre>    $form-&gt;process( params =&gt; {....} );
    $form-&gt;field('my_repeatable')-&gt;add_extra(1);
    </pre> <p>This might be useful if the form is being re-presented to the user.</p> </dd> 
<dt>setup_for_js</dt> 
<dd> <pre>    setup_for_js =&gt; 1
    </pre> <p>Saves information in the form for javascript to use when adding repeatable elements. If using the example javascript, you also must set 'do_wrapper' in the Repeatable field and use the Bootstrap widget wrapper (or wrap the repeatable elements in a 'controls' div by setting tags =&gt; { controls_div =&gt; 1 }. See t/repeatable/js.t for an example. See also HTML::FormHandler::Render::RepeatableJs and HTML::FormHandler::Field::AddElement.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
