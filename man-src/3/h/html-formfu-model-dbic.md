---
title: "HTML::FormFu::Model::DBIC(3)"
name: "html-formfu-model-dbic"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-model-dbic/"
description: "HTML::FormFu::Model::DBIC – Integrate HTML::FormFu with DBIx::Class"
---

<p>HTML::FormFu::Model::DBIC – Integrate HTML::FormFu with DBIx::Class</p> <h2>VERSION</h2>
<p>version 2.03</p> <h2>SYNOPSIS</h2>
<p>Example of typical use in a Catalyst controller:</p><pre><code>    sub edit : Chained {
        my ( $self, $c ) = @_;
        my $form = $c-&gt;stash-&gt;{form};
        my $book = $c-&gt;stash-&gt;{book};
        if ( $form-&gt;submitted_and_valid ) {
            # update dbic row with submitted values from form
            $form-&gt;model-&gt;update( $book );
            $c-&gt;response-&gt;redirect( $c-&gt;uri_for('view', $book-&gt;id) );
            return;
        }
        elsif ( !$form-&gt;submitted ) {
            # use dbic row to set form's default values
            $form-&gt;model-&gt;default_values( $book );
        }
        return;
    }</code></pre><h2>SETUP</h2>
<p>For the form object to be able to access your DBIx::Class schema, it needs to be placed on the form stash, with the name &quot;schema&quot;.</p>
<p>This is easy if you're using Catalyst-Controller-HTML-FormFu, as you can set this up to happen in your Catalyst app's config file.</p>
<p>For example, if your model is named &quot;MyApp::Model::Corp&quot;, you would set this (in Config::General format):</p>

<pre>    &lt;Controller::HTML::FormFu&gt;
        &lt;model_stash&gt;
            schema Corp
        &lt;/model_stash&gt;
    &lt;/Controller::HTML::FormFu&gt;
</pre>
<p>Or if your app's config file is in YAML format:</p>

<pre>    'Controller::HTML::FormFu':
        model_stash:
            schema: Corp
</pre> <h2>METHODS</h2> <h3>default_values</h3>
<p>Arguments: $dbic_row, [\%config]</p>
<p>Return Value: $form</p>

<pre>    $form-&gt;model-&gt;default_values( $dbic_row );
</pre>
<p>Set a form's default values from the database, to allow a user to edit them.</p> <h3>update</h3>
<p>Arguments: [$dbic_row], [\%config]</p>
<p>Return Value: $dbic_row</p>

<pre>    $form-&gt;model-&gt;update( $dbic_row );
</pre>
<p>Update the database with the submitted form values.</p> <h3>create</h3>
<p>Arguments: [\%config]</p>
<p>Return Value: $dbic_row</p>

<pre>    my $dbic_row = $form-&gt;model-&gt;create( {resultset =&gt; 'Book'} );
</pre>
<p>Like &quot;update&quot;, but doesn't require a $dbic_row argument.</p>
<p>You need to ensure the DBIC schema is available on the form stash - see &quot;SYNOPSIS&quot; for an example config.</p>
<p>The &quot;resultset&quot; must be set either in the method arguments, or the form or block's &quot;model_config&quot;.</p>
<p>An example of setting the ResultSet name on a Form:</p>

<pre>    ---
    model_config:
      resultset: FooTable
    elements:
      # [snip]
</pre> <h3>options_from_model</h3>
<p>Populates a multi-valued field with values from the database.</p>
<p>This method should not be called directly, but is called for you during &quot;$form-&gt;process&quot; by fields that inherit from HTML::FormFu::Element::_Group. This includes:</p>
<dl> 
<dt>HTML::FormFu::Element::Select</dt> 
 
<dt>HTML::FormFu::Element::Checkboxgroup</dt> 
 
<dt>HTML::FormFu::Element::Radiogroup</dt> 
 
<dt>HTML::FormFu::Element::ComboBox</dt> 

</dl>
<p>To use you must set the appropriate &quot;resultset&quot; on the element &quot;model_config&quot;:</p>

<pre>    element:
      - type: Select
        name: foo
        model_config:
          resultset: TableClass
</pre> <h2>BUILDING FORMS</h2> <h3>single table</h3>
<p>To edit the values in a row with no related rows, the field names simply have to correspond to the database column names.</p>
<p>For the following DBIx::Class schema:</p>

<pre>    package MySchema::Book;
    use base 'DBIx::Class';
    __PACKAGE__-&gt;load_components(qw/ Core /);
    __PACKAGE__-&gt;table(&quot;book&quot;);
    __PACKAGE__-&gt;add_columns(
        id     =&gt; { data_type =&gt; &quot;INTEGER&quot; },
        title  =&gt; { data_type =&gt; &quot;TEXT&quot; },
        author =&gt; { data_type =&gt; &quot;TEXT&quot; },
        blurb  =&gt; { data_type =&gt; &quot;TEXT&quot; },
    );
    __PACKAGE__-&gt;set_primary_key(&quot;id&quot;);
    1;
</pre>
<p>A suitable form for this might be:</p>

<pre>    elements:
      - type: Text
        name: title
      - type: Text
        name: author
      - type: Textarea
        name: blurb
</pre> <h3>might_have and has_one relationships</h3>
<p>Set field values from a related row with a &quot;might_have&quot; or &quot;has_one&quot; relationship by placing the fields within a Block (or any element that inherits from Block, such as Fieldset) with its &quot;nested_name&quot; in HTML::FormFu set to the relationship name.</p>
<p>For the following DBIx::Class schemas:</p>

<pre>    package MySchema::Book;
    use base 'DBIx::Class';
    __PACKAGE__-&gt;load_components(qw/ Core /);
    __PACKAGE__-&gt;table(&quot;book&quot;);
    __PACKAGE__-&gt;add_columns(
        id    =&gt; { data_type =&gt; &quot;INTEGER&quot; },
        title =&gt; { data_type =&gt; &quot;TEXT&quot; },
    );
    __PACKAGE__-&gt;set_primary_key(&quot;id&quot;);
    __PACKAGE__-&gt;might_have( review =&gt; 'MySchema::Review', 'book' );
    1;
    package MySchema::Review;
    use base 'DBIx::Class';
    __PACKAGE__-&gt;load_components(qw/ Core /);
    __PACKAGE__-&gt;table(&quot;review&quot;);
    __PACKAGE__-&gt;add_columns(
        id          =&gt; { data_type =&gt; &quot;INTEGER&quot; },
        book        =&gt; { data_type =&gt; &quot;INTEGER&quot;, is_nullable =&gt; 1 },
        review_text =&gt; { data_type =&gt; &quot;TEXT&quot; },
    );
    __PACKAGE__-&gt;set_primary_key(&quot;book&quot;);
    __PACKAGE__-&gt;belongs_to( book =&gt; 'MySchema::Book' );
    1;
</pre>
<p>A suitable form for this would be:</p>

<pre>    elements:
      - type: Text
        name: title
      - type: Block
        nested_name: review
        elements:
          - type: Textarea
            name: review_text
</pre>
<p>For &quot;might_have&quot; and &quot;has_one&quot; relationships, you generally shouldn't need to have a field for the related table's primary key, as DBIx::Class will handle retrieving the correct row automatically.</p>
<p>You can also set a &quot;has_one&quot; or &quot;might_have&quot; relationship using a multi value field like Select.</p>

<pre>    elements:
      - type: Text
        name: title
      - type: Select
        nested: review
        model_config:
          resultset: Review
</pre>
<p>This will load all reviews into the select field. If you select a review from that list, a current relationship to a review is removed and the new one is added. This requires that the primary key of the &quot;Review&quot; table and the foreign key do not match.</p> <h3>has_many and many_to_many relationships</h3>
<p>The general principle is the same as for &quot;might_have&quot; and &quot;has_one&quot; above, except you should use a Repeatable element instead of a Block, and it needs to contain a Hidden field corresponding to the primary key of the related table.</p>
<p>The Repeatable block's nested_name must be set to the name of the relationship.</p>
<p>The Repeable block's increment_field_names must be true (which is the default value).</p>
<p>The Repeable block's counter_name must be set to the name of a Hidden field, which is placed outside of the Repeatable block. This field is used to store a count of the number of repetitions of the Repeatable block were created. When the form is submitted, this value is used during &quot;$form-&gt;process&quot; to ensure the form is rebuilt with the correct number of repetitions.</p>
<p>To allow the user to add new related rows, either &quot;empty_rows&quot; or &quot;new_rows_max&quot; must be set - see &quot;Config options for Repeatable blocks&quot; below.</p>
<p>For the following DBIx::Class schemas:</p>

<pre>    package MySchema::Book;
    use base 'DBIx::Class';
    __PACKAGE__-&gt;load_components(qw/ Core /);
    __PACKAGE__-&gt;table(&quot;book&quot;);
    __PACKAGE__-&gt;add_columns(
        id    =&gt; { data_type =&gt; &quot;INTEGER&quot; },
        title =&gt; { data_type =&gt; &quot;TEXT&quot; },
    );
    __PACKAGE__-&gt;set_primary_key(&quot;id&quot;);
    __PACKAGE__-&gt;has_many( review =&gt; 'MySchema::Review', 'book' );
    1;
    package MySchema::Review;
    use base 'DBIx::Class';
    __PACKAGE__-&gt;load_components(qw/ Core /);
    __PACKAGE__-&gt;table(&quot;review&quot;);
    __PACKAGE__-&gt;add_columns(
        book        =&gt; { data_type =&gt; &quot;INTEGER&quot; },
        review_text =&gt; { data_type =&gt; &quot;TEXT&quot; },
    );
    __PACKAGE__-&gt;set_primary_key(&quot;book&quot;);
    __PACKAGE__-&gt;belongs_to( book =&gt; 'MySchema::Book' );
    1;
</pre>
<p>A suitable form for this might be:</p>

<pre>    elements:
      - type: Text
        name: title
      - type: Hidden
        name: review_count
      - type: Repeatable
        nested_name: review
        counter_name: review_count
        model_config:
          empty_rows: 1
        elements:
          - type: Hidden
            name: book
          - type: Textarea
            name: review_text
</pre> <h3>belongs_to relationships</h3>
<p>Belongs-to relationships can be edited / created with a ComboBox element. If the user selects a value with the Select field, the belongs-to will be set to an already-existing row in the related table. If the user enters a value into the Text field, the belongs-to will be set using a newly-created row in the related table.</p>

<pre>    elements:
      - type: ComboBox
        name: author
        model_config:
          resultset: Author
          select_column: id
          text_column: name
</pre>
<p>The element name should match the relationship name. &quot;$field-&gt;model_config-&gt;{select_column}&quot; should match the related primary column. &quot;$field-&gt;model_config-&gt;{text_column}&quot; should match the related text column.</p> <h3>many_to_many selection</h3>
<p>To select / deselect rows from a &quot;many_to_many&quot; relationship, you must use a multi-valued element, such as a Checkboxgroup or a Select with multiple set.</p>
<p>The field's name must be set to the name of the &quot;many_to_many&quot; relationship.</p>
<p><i>default_column</i></p>
<p>If you want to search / associate the related table by a column other it's primary key, set &quot;$field-&gt;model_config-&gt;{default_column}&quot;.</p>

<pre>    ---
    element:
        - type: Checkboxgroup
          name: authors
          model_config:
            default_column: foo
</pre>
<p><i>link_values</i></p>
<p>If you want to set columns on the link table you can do so if you add a &quot;link_values&quot; attribute to &quot;model_config&quot;:</p>

<pre>    ---
    element:
        - type: Checkboxgroup
          name: authors
          model_config:
            link_values:
              foo: bar
</pre>
<p><i>additive</i></p>
<p>The default implementation will first remove all related objects and set the new ones (see &lt;http://search.cpan.org/perldoc?DBIx::Class::Relationship::Base#set_$rel&gt;). If you want to add the selected objects to the current set of objects set &quot;additive&quot; in the &quot;model_config&quot;.</p>

<pre>    ---
    element:
        - type: Checkboxgroup
          name: authors
          model_config:
            additive: 1
            options_from_model: 0
</pre>
<p>&quot;options_from_model&quot; is set to 0 because it will try to fetch all objects from the result class &quot;Authors&quot; if &quot;model_config&quot; is specified without a &quot;resultset&quot; attribute.)</p> <h2>COMMON ARGUMENTS</h2>
<p>The following items are supported in the optional &quot;config&quot; hash-ref argument to the methods default_values, update and create.</p>
<dl> 
<dt>base</dt> 
<dd>If you want the method to process a particular Block element, rather than the whole form, you can pass the element as a &quot;base&quot; argument.  <pre>    $form-&gt;default_values(
        $row,
        {
            base =&gt; $formfu_element,
        },
    );
    </pre> </dd> 
<dt>nested_base</dt> 
<dd>If you want the method to process a particular Block element by name, you can pass the name as an argument.  <pre>    $form-&gt;default_values(
        $row,
        {
            nested_base =&gt; 'foo',
        }'
    );
    </pre> </dd>
</dl> <h2>CONFIGURATION</h2> <h3>Config options for fields</h3>
<p>The following items are supported as &quot;model_config&quot; options on form fields.</p>
<dl> 
<dt>accessor</dt> 
<dd>If set, &quot;accessor&quot; will be used as a method-name accessor on the &quot;DBIx::Class&quot; row object, instead of using the field name.</dd> 
<dt>ignore_if_empty</dt> 
<dd>If the submitted value is blank, no attempt will be made to save it to the database.</dd> 
<dt>null_if_empty</dt> 
<dd>If the submitted value is blank, save it as NULL to the database. Normally an empty string is saved as NULL when its corresponding field is numeric, and as an empty string when its corresponding field is a text field. This option is useful for changing the default behavior for text fields.</dd> 
<dt>delete_if_empty</dt> 
<dd>Useful for editing a &quot;might_have&quot; related row containing only one field. <p>If the submitted value is blank, the related row is deleted.</p> <p>For the following DBIx::Class schemas:</p>  <pre>    package MySchema::Book;
    use base 'DBIx::Class';
    __PACKAGE__-&gt;load_components(qw/ Core /);
    __PACKAGE__-&gt;table(&quot;book&quot;);
    __PACKAGE__-&gt;add_columns(
        id    =&gt; { data_type =&gt; &quot;INTEGER&quot; },
        title =&gt; { data_type =&gt; &quot;TEXT&quot; },
    );
    __PACKAGE__-&gt;set_primary_key(&quot;id&quot;);
    __PACKAGE__-&gt;might_have( review =&gt; 'MySchema::Review', 'book' );
    1;
    package MySchema::Review;
    use base 'DBIx::Class';
    __PACKAGE__-&gt;load_components(qw/ Core /);
    __PACKAGE__-&gt;table(&quot;review&quot;);
    __PACKAGE__-&gt;add_columns(
        book        =&gt; { data_type =&gt; &quot;INTEGER&quot; },
        review_text =&gt; { data_type =&gt; &quot;TEXT&quot; },
    );
    __PACKAGE__-&gt;set_primary_key(&quot;book&quot;);
    __PACKAGE__-&gt;belongs_to( book =&gt; 'MySchema::Book' );
    1;
    </pre> <p>A suitable form for this would be:</p>  <pre>    elements:
      - type: Text
        name: title
      - type: Block
        nested_name: review
        elements:
          - type: Text
            name: review_text
            model_config:
              delete_if_empty: 1
    </pre> </dd> 
<dt>label</dt> 
<dd>To use a column value for a form field's label.</dd>
</dl> <h3>Config options for fields within a Repeatable block</h3>
<dl> 
<dt>delete_if_true</dt> 
<dd>Intended for use on a Checkbox field. <p>If the checkbox is checked, the following occurs: for a has-many relationship, the related row is deleted; for a many-to-many relationship, the relationship link is removed.</p> <p>An example of use might be:</p>  <pre>    elements:
      - type: Text
        name: title
      - type: Hidden
        name: review_count
      - type: Repeatable
        nested_name: review
        counter_name: review_count
        elements:
          - type: Hidden
            name: book
          - type: Textarea
            name: review_text
          - type: Checkbox
            name: delete_review
            label: 'Delete Review?'
            model_config:
              delete_if_true: 1
    </pre> <p>Note: make sure the name of this field does not clash with one of your DBIx::Class::Row method names (e.g. &quot;delete&quot;) - see &quot;CAVEATS&quot;.</p> </dd>
</dl> <h3>Config options for Repeatable blocks</h3>
<dl> 
<dt>empty_rows</dt> 
<dd>For a Repeatable block corresponding to a has-many or many-to-many relationship, to allow the user to insert new rows, set &quot;empty_rows&quot; to the number of extra repetitions you wish added to the end of the Repeatable block.</dd> 
<dt>new_rows_max</dt> 
<dd>Set to the maximum number of new rows that a Repeatable block is allowed to add. <p>If not set, it will fallback to the value of &quot;empty_rows&quot;.</p> </dd>
</dl> <h3>Config options for options_from_model</h3>
<p>The column used for the element values is set with the &quot;model_config&quot; value &quot;id_column&quot; - or if not set, the table's primary column is used.</p>

<pre>    element:
      - type: Select
        name: foo
        model_config:
          resultset: TableClass
          id_column: pk_col
</pre>
<p>The column used for the element labels is set with the &quot;model_config&quot; value &quot;label_column&quot; - or if not set, the first text/varchar column found in the table is used - or if one is not found, the &quot;id_column&quot; is used instead.</p>

<pre>    element:
      - type: Select
        name: foo
        model_config:
          resultset: TableClass
          label_column: label_col
</pre>
<p>To pass the database label values via the form's localization object, set &quot;localize_label&quot;</p>

<pre>    element:
      - type: Select
        name: foo
        model_config:
          localize_label: 1
</pre>
<p>You can set a &quot;condition&quot;, which will be passed as the 1st argument to &quot;search&quot; in DBIx::Class::ResultSet.</p>

<pre>    element:
      - type: Select
        name: foo
        model_config:
          resultset: TableClass
          condition:
            type: is_foo
</pre>
<p>You can set a &quot;condition_from_stash&quot;, which will be passed as the 1st argument to &quot;search&quot; in DBIx::Class::ResultSet.</p>
<p>&quot;key&quot; is the column-name to be passed to search, and &quot;stash_key&quot; is the name of a key on the form stash from which the value to be passed to search is found.</p>

<pre>    element:
      - type: Select
        name: foo
        model_config:
          resultset: TableClass
          condition_from_stash:
            key: stash_key
</pre>
<p>Is comparable to:</p>

<pre>    $form-&gt;element({
        type =&gt; 'Select',
        name =&gt; 'foo',
        model_config =&gt; {
            resultset =&gt; 'TableClass',
            condition =&gt; {
                key =&gt; $form-&gt;stash-&gt;{stash_key}
            }
        }
    })
</pre>
<p>If the value in the stash is nested in a data-structure, you can access it by setting &quot;expand_stash_dots&quot;. As you can see in the example below, it automatically handles calling methods on objects, accessing hash-keys on hash-references, and accessing array-slots on array references.</p>

<pre>    element:
      - type: Select
        name: foo
        model_config:
          resultset: TableClass
          condition_from_stash:
            key: foo.bar.0
          expand_stash_dots: 1
</pre>
<p>Is comparable to:</p>

<pre>    $form-&gt;element({
        type =&gt; 'Select',
        name =&gt; 'foo',
        model_config =&gt; {
            resultset =&gt; 'TableClass',
            condition =&gt; {
                key =&gt; $form-&gt;stash-&gt;{foo}-&gt;bar-&gt;[0];
            }
        }
    })
    # Where stash returns a hashref.
    # The 'foo' hash-key returns an object.
    # The object-method 'bar' returns an arrayref.
    # The first array slot returns the value used in the query.
</pre>
<p>You can set &quot;attributes&quot;, which will be passed as the 2nd argument to &quot;search&quot; in DBIx::Class::ResultSet.</p>
<p><i>ENUM Column Type</i></p>
<p>If the field name matches (case-insensitive) a column name with type 'ENUM' and the Schema contains enum values in &quot;$resultset-&gt;column_info($name)-&gt;{extra}{list}&quot;, the field's options will be populated with the enum values.</p> <h2>FAQ</h2> <h3>Add extra values not in the form</h3>
<p>To update values to the database which weren't submitted to the form, you can first add them to the form with add_valid.</p>

<pre>    my $passwd = generate_passwd();
    $form-&gt;add_valid( passwd =&gt; $passwd );
    $form-&gt;model-&gt;update( $row );
</pre>
<p>&quot;add_valid&quot; works for fieldnames that don't exist in the form.</p> <h3>Set a field read only</h3>
<p>You can make a field read only. The value of such fields cannot be changed by the user even if they submit a value for it.</p>

<pre>  $field-&gt;model_config-&gt;{read_only} = 1;
  - Name: field
    model_config:
      read_only: 1
</pre>
<p>See HTML::FormFu::Element::Label.</p> <h2>CAVEATS</h2>
<p>To ensure your column's inflators and deflators are called, we have to get / set values using their named methods, and not with &quot;get_column&quot; / &quot;set_column&quot;.</p>
<p>Because of this, beware of having column names which clash with DBIx::Class built-in method-names, such as &quot;delete&quot;. - It will have obviously undesirable results!</p> <h2>REMOVED METHODS</h2> <h3>new_empty_row</h3>
<p>See &quot;empty_rows&quot; in &quot;Config options for Repeatable blocks&quot; instead.</p> <h3>new_empty_row_multi</h3>
<p>See &quot;new_rows_max&quot; in &quot;Config options for Repeatable blocks&quot; instead.</p> <h3>Range constraint</h3>
<p>See &quot;empty_rows&quot; in &quot;Config options for Repeatable blocks&quot; instead.</p> <h2>SUPPORT</h2>
<p>Project Page:</p>
<p>&lt;http://code.google.com/p/html-formfu/&gt;</p>
<p>Mailing list:</p>
<p>&lt;http://lists.scsys.co.uk/cgi-bin/mailman/listinfo/html-formfu&gt;</p>
<p>Mailing list archives:</p>
<p>&lt;http://lists.scsys.co.uk/pipermail/html-formfu/&gt;</p> <h2>BUGS</h2>
<p>Please submit bug reports to the Debian Bug Tracker. You can use <b><a href="/docs/linux/man/1-reportbug/">reportbug</a></b>(1) to do so interactively. A list of reported bugs can be found at &lt;http://bugs.debian.org/libhtml-formfu-perl&gt;.</p>
<p>For upstream bug reports / feature requests look at &lt;http://code.google.com/p/html-formfu/issues/list&gt; (preferred) or &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=HTML-FormFu&gt;.</p> <h2>GITHUB REPOSITORY</h2>
<p>This module's sourcecode is maintained in a git repository at &lt;git://github.com/fireartist/HTML-FormFu-Model-DBIC.git&gt;</p>
<p>The project page is &lt;https://github.com/fireartist/HTML-FormFu-Model-DBIC&gt;</p> <h2>SEE ALSO</h2>
<p>HTML::FormFu, DBIx::Class, Catalyst::Controller::HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks</p> <h2>CONTRIBUTORS</h2>
<p>Based on the code of &quot;DBIx::Class::HTML::FormFu&quot;, which was contributed to by:</p>
<p>Adam Herzog</p>
<p>Daisuke Maki</p>
<p>Mario Minati</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007 by Carl Franks</p>
<p>Based on the original source code of DBIx::Class::HTMLWidget, copyright Thomas Klausner.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
