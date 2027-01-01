---
title: "HTML::FormHandler::Field::Select(3)"
name: "html-formhandler-field-select"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-select/"
description: "HTML::FormHandler::Field::Select – select fields"
---

<p>HTML::FormHandler::Field::Select – select fields</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>DESCRIPTION</h2>
<p>This is a field that includes a list of possible valid options. This can be used for select and multiple-select fields. Widget type is 'select'.</p>
<p>Because select lists and checkbox_groups do not return an HTTP parameter when the entire list is unselected, the Select field must assume that the lack of a param means unselection. So to avoid setting a Select field, it must be set to inactive, not merely not included in the HTML for a form.</p>
<p>This field type can also be used for fields that use the 'radio_group' widget, and the 'checkbox_group' widget (for selects with multiple flag turned on, or that use the Multiple field).</p> <h3>options</h3>
<p>The 'options' array can come from a number of different places:</p>
<dl> 
<dt>From a field declaration</dt> 
<dd>In a field declaration:  <pre>   has_field 'opt_in' =&gt; ( type =&gt; 'Select', widget =&gt; 'RadioGroup',
      options =&gt; [{ value =&gt; 0, label =&gt; 'No'}, { value =&gt; 1, label =&gt; 'Yes'} ] );
    </pre> </dd> 
<dt>From a field class 'build_options' method</dt> 
<dd>In a custom field class:  <pre>   package MyApp::Field::WeekDay;
   use Moose;
   extends 'HTML::FormHandler::Field::Select';
   ....
   sub build_options {
       my $i = 0;
       my @days = ('Sunday', 'Monday', 'Tuesday', 'Wednesday',
           'Thursday', 'Friday', 'Saturday' );
       return [
           map {
               {   value =&gt; $i++, label =&gt; $_ }
           } @days
       ];
   }
    </pre> </dd> 
<dt>From a coderef supplied to the field definition</dt> 
<dd> <pre>   has_field 'flim' =&gt; ( type =&gt; 'Select', options_method =&gt; \&amp;flim_options );
   sub flim_options {  &lt;return options array&gt; }
    </pre> </dd> 
<dt>From a form 'options_&lt;field_name&gt;' method or attribute</dt> 
<dd> <pre>   has_field 'fruit' =&gt; ( type =&gt; 'Select' );
   sub options_fruit {
       return (
           1   =&gt; 'apples',
           2   =&gt; 'oranges',
           3   =&gt; 'kiwi',
       );
   }
   -- or --
   has 'options_fruit' =&gt; ( is =&gt; 'rw', traits =&gt; ['Array'],
       default =&gt; sub { [1 =&gt; 'apples', 2 =&gt; 'oranges',
           3 =&gt; 'kiwi'] } );
    </pre> <p>Notice that, as a convenience, you can return a simple array (or arrayref) for the options array in the 'options_field_name' method. The hashrefs with 'value' and 'label' keys will be constructed for you by FormHandler.</p> </dd> 
<dt>From the database</dt> 
<dd>The final source of the options array is a database when the name of the accessor is a relation to the table holding the information used to construct the select list. The primary key is used as the value. The other columns used are:  <pre>    label_column  --  Used for the labels in the options (default 'name')
    active_column --  The name of the column to be used in the query (default 'active')
                      that allows the rows retrieved to be restricted
    sort_column   --  The name or arrayref of names of the column(s) used to sort the options
    </pre> <p>See also HTML::FormHandler::Model::DBIC, the 'lookup_options' method.</p> </dd>
</dl>
<p>The options field should contain one of the following data structures:</p>
<dl> 
<dt>ArrayRef of HashRefs</dt> 
<dd>Each hash reference defines an option, with the label and value attributes corresponding to those of the HTML field.</dd> 
<dt>ArrayRef</dt> 
<dd>A list of key/value pairs corresponding to HTML field values and labels.</dd> 
<dt>ArrayRef containing one ArrayRef</dt> 
<dd>Each item inside the inner ArrayRef defines both the label and value of an option.</dd>
</dl> <h3>Customizing options</h3>
<p>Additional attributes can be added in the options array hashref, by using the 'attributes' key. If you have custom rendering code, you can add any additional key that you want, of course.</p>
<p>Note that you should *not* set 'checked' or 'selected' attributes in options. That is handled by setting a field default.</p>
<p>An options array with an extra 'note' key:</p>

<pre>   sub options_license
   {
      my $self = shift;
      return unless $self-&gt;schema;
      my $licenses = $self-&gt;schema-&gt;resultset('License')-&gt;search({active =&gt; 1},
           {order_by =&gt; 'sequence'});
      my @selections;
      while ( my $license = $licenses-&gt;next ) {
         push @selections, { value =&gt; $license-&gt;id, label =&gt; $license-&gt;label,
              note =&gt; $license-&gt;note };
      }
      return @selections;
   }
</pre>
<p>Setting the select element to disabled:</p>

<pre>   sub options_license
   {
      my $self = shift;
      return unless $self-&gt;schema;
      my $licenses = $self-&gt;schema-&gt;resultset('License')-&gt;search(undef,
           {order_by =&gt; 'sequence'});
      my @selections;
      while ( my $license = $licenses-&gt;next ) {
         push @selections, { value =&gt; $license-&gt;id, label =&gt; $license-&gt;label,
              attributes =&gt; { disabled =&gt; ($license-&gt;active == 0) ? 1 : 0 } };
      }
      return @selections;
   }
</pre>
<p>You can also divide the options up into option groups. See the section on rendering.</p> <h3>Reloading options</h3>
<p>If the options come from the options_&lt;fieldname&gt; method or the database, they will be reloaded every time the form is reloaded because the available options may have changed. To prevent this from happening when the available options are known to be static, set the 'do_not_reload' flag, and the options will not be reloaded after the first time</p> <h3>Sorting options</h3>
<p>The sorting of the options may be changed using a 'sort_options' method in a custom field class. The 'Multiple' field uses this method to put the already selected options at the top of the list. Note that this won't work with option groups.</p> <h2>Attributes and Methods</h2> <h3>options</h3>
<p>The options available for this field as defined in the &quot;DESCRIPTION&quot; above.</p> <h3>options_method</h3>
<p>Coderef of method to return options</p> <h3>multiple</h3>
<p>If true allows multiple input values</p> <h3>size</h3>
<p>This can be used to store how many items should be offered in the UI at a given time. Defaults to 0.</p> <h3>empty_select</h3>
<p>Set to the string value of the select label if you want the renderer to create an empty select value. This only affects rendering - it does not add an entry to the list of options.</p>

<pre>   has_field 'fruit' =&gt; ( type =&gt; 'Select',
        empty_select =&gt; '---Choose a Fruit---' );
</pre> <h3>value_when_empty</h3>
<p>Usually the empty value is an empty arrayref. This attribute allows changing that. Used by SelectCSV field.</p> <h3>label_column</h3>
<p>Sets or returns the name of the method to call on the foreign class to fetch the text to use for the select list.</p>
<p>Refers to the method (or column) name to use in a related object class for the label for select lists.</p>
<p>Defaults to &quot;name&quot;.</p> <h3>localize_labels</h3>
<p>For the renderers: whether or not to call the localize method on the select labels. Default is off.</p> <h3>active_column</h3>
<p>Sets or returns the name of a boolean column that is used as a flag to indicate that a row is active or not. Rows that are not active are ignored.</p>
<p>The default is &quot;active&quot;.</p>
<p>If this column exists on the class then the list of options will included only rows that are marked &quot;active&quot;.</p>
<p>The exception is any columns that are marked inactive, but are also part of the input data will be included with brackets around the label. This allows updating records that might have data that is now considered inactive.</p> <h3>auto_widget_size</h3>
<p>This is a way to provide a hint as to when to automatically select the widget to display for fields with a small number of options. For example, this can be used to decided to display a radio select for select lists smaller than the size specified.</p>
<p>See select_widget below.</p> <h3>sort_column</h3>
<p>Sets or returns the column or arrayref of columns used in the foreign class for sorting the options labels. Default is undefined.</p>
<p>If not defined the label_column is used as the sort condition.</p> <h3>select_widget</h3>
<p>If the widget is 'select' for the field then will look if the field also has a auto_widget_size. If the options list is less than or equal to the auto_widget_size then will return &quot;radio_group&quot; if multiple is false, otherwise will return &quot;checkbox_group&quot;.</p> <h3>as_label</h3>
<p>Returns the option label for the option value that matches the field's current value. Can be helpful for displaying information about the field in a more friendly format.</p> <h3>no_option_validation</h3>
<p>Set this flag to true if you don't want to validate the options that are submitted. This would generally only happen if the options are generated via javascript.</p> <h3>error messages</h3>
<p>Customize 'select_invalid_value' and 'select_not_multiple'. Though neither of these messages should really be seen by users in a properly constructed select.</p> <h2>Rendering</h2>
<p>The 'select' field can be rendered by the 'Select', 'RadioGroup', and 'CheckboxGroup' widgets. 'RadioGroup' is for a single select, and 'CheckboxGroup' is for a multiple select.</p>
<p>Option groups can be rendered by providing an options arrays with 'group' elements containing options:</p>

<pre>    sub options_testop { (
        {
            group =&gt; 'First Group',
            options =&gt; [
                { value =&gt; 1, label =&gt; 'One' },
                { value =&gt; 2, label =&gt; 'Two' },
                { value =&gt; 3, label =&gt; 'Three' },
            ],
        },
        {
            group =&gt; 'Second Group',
            options =&gt; [
                { value =&gt; 4, label =&gt; 'Four' },
                { value =&gt; 5, label =&gt; 'Five' },
                { value =&gt; 6, label =&gt; 'Six' },
            ],
        },
    ) }
</pre>
<p>The select rendering widgets all have a 'render_option' method, which may be useful for situations when you want to split up the rendering of a radio group or checkbox group.</p> <h3>Rendering with Template Toolkit</h3>
<p>Calling 'options' from Template Toolkit can causes issues with wantarray when there is only a single option. As a solution you should use 'options_ref'.</p> <h2>Database relations</h2>
<p>Also see HTML::FormHandler::TraitFor::Model::DBIC.</p>
<p>The single select is for a DBIC 'belongs_to' relation. The multiple select is for a 'many_to_many' relation.</p>
<p>There is very limited ability to do multiple select with 'has_many' relations. It will only work in very specific circumstances, and requires setting the 'has_many' attribute to the name of the primary key of the related table. This is a somewhat peculiar data structure for a relational database, and may not be what you really want. A 'has_many' is usually represented with a Repeatable field, and may require custom code if the form structure doesn't match the database structure. See HTML::FormHandler::Manual::Cookbook.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
