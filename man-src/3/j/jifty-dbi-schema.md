---
title: "Jifty::DBI::Schema(3)"
name: "jifty-dbi-schema"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-schema/"
description: "Jifty::DBI::Schema – Use a simple syntax to describe a Jifty table."
---

<p>Jifty::DBI::Schema – Use a simple syntax to describe a Jifty table.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Model::Page;
    use Jifty::DBI::Schema;
    use Jifty::DBI::Record schema {
    # ... your columns here ...
    };</code></pre><h2>DESCRIPTION</h2>
<p>Each Jifty Application::Model::Class module describes a record class for a Jifty application. Each &quot;column&quot; statement sets out the name and attributes used to describe the column in a backend database, in user interfaces, and other contexts. For example:</p>

<pre>    column content =&gt;
       type is 'text',
       label is 'Content',
       render as 'textarea';
</pre>
<p>defines a column called &quot;content&quot; that is of type &quot;text&quot;. It will be rendered with the label &quot;Content&quot; (note the capital) and as a &quot;textarea&quot; in a HTML form.</p>
<p>Jifty::DBI::Schema builds a Jifty::DBI::Column. That class defines other attributes for database structure that are not exposed directly here. One example of this is the &quot;refers_to&quot; method used to create associations between classes.</p>
<p>It re-exports &quot;defer&quot; and &quot;lazy&quot; from Scalar::Defer, for setting parameter fields that must be recomputed at request-time:</p>

<pre>    column name =&gt;
        default is defer { Jifty-&gt;web-&gt;current_user-&gt;name };
</pre>
<p>See Scalar::Defer for more information about &quot;defer&quot;.</p> <h3>filter_die</h3> <h2>FUNCTIONS</h2>
<p>All these functions are exported. However, if you use the &quot;schema&quot; helper function, they will be unimported at the end of the block passed to &quot;schema&quot;.</p> <h3>schema</h3>
<p>Takes a block with schema declarations. Unimports all helper functions after executing the code block. Usually used at &quot;BEGIN&quot; time via this idiom:</p>

<pre>    use Jifty::DBI::Record schema { ... };
</pre>
<p>If your application subclasses &quot;::Record&quot;, then write this instead:</p>

<pre>    use MyApp::Record schema { ... };
</pre> <h3>column</h3>
<p>DEPRECATED. This method of defining columns will not work anymore. Please use the &quot;schema {}&quot; method documented above.</p> <h3>merge_params HASHREF HASHREF</h3>
<p>Takes two hashrefs. Merges them together and returns the merged hashref.</p>

<pre>    - Empty fields in subclasses don't override nonempty fields in superclass anymore.
    - Arrays don't merge; e.g. if parent class's valid_values is [1,2,3,4], and
      subclass's valid_values() is [1,2], they don't somehow become [1,2,3,4,1,2].
</pre>
<p>BUG: This should either be a private routine or factored out into Jifty::Util</p> <h3>register_types</h3> <h3>references</h3>
<p>Indicates that the column references an object or a collection of objects in another class. You may refer to either a class that inherits from Jifty::Record by a primary key in that class or to a class that inherits from Jifty::Collection.</p>
<p><i>referencing a record</i></p>
<p>Correct usage is &quot;references Application::Model::OtherClass by 'column_name'&quot;, where Application::Model::OtherClass is a valid Jifty model, subclass of Jifty::Record, and 'column_name' is a distinct column of OtherClass. You can omit &quot;by 'column_name'&quot; and the column name 'id' will be used.</p>
<p>At this moment you must specify type of the column your self to match type of the column you refer to.</p>
<p>You can name a column as combination of 'name' and 'by', for example:</p>

<pre>    column user_name =&gt; references App::Model::User by 'name', type is 'varchar(64)';
</pre>
<p>Then user, user_name and respective setters will be generated. user method will return object, user_name will return actual value. Note that if you're using some magic on load for user records then to get real name of loaded record you should use &quot;$record-&gt;user-&gt;name&quot; instead.</p>
<p>In the above case name of the column in the DB will be 'user_name'. If you don't like suffixes like '_id', '_name' and other in the DB then you can name column without suffix, for example:</p>

<pre>    column user =&gt; references App::Model::User by 'name', type is 'varchar(64)';
</pre>
<p>In this case name of the column in the DB will be 'user', accessors will be the same as in above example.</p>
<p><i>referencing a collection</i></p>
<p>Correct usage is &quot;references Application::Model::OtherCollection by 'column_name'&quot;, where Application::Model::OtherCollection is a valid Jifty model, subclass of Jifty::Collection, and 'column_name' is a column of records in OtherCollection. In this case &quot;by 'column_name'&quot; is not optional.</p>
<p>Columns that refers to a collection are virtual and can be changed. So such columns in a model doesn't create real columns in the DB, but instead it's way to name collection of records that refer to this records.</p>
<p><i>example</i></p>
<p>Simple model with users and multiple phone records per user:</p>

<pre>    package TestApp::Model::User;
    use Jifty::DBI::Schema;
    use Jifty::DBI::Record schema {
        column name  =&gt; type is 'varchar(18)';
        ...
        column phones =&gt; references TestApp::Model::PhoneCollection by 'user';
    };
    package TestApp::Model::Phone;
    use Jifty::DBI::Schema;
    use Jifty::DBI::Record schema {
        column user  =&gt; references TestApp::Model::User by 'id',
            is mandatory;
        column type  =&gt; ...;
        column value =&gt; ...;
    };
</pre>
<p>From a user record you get his phones and do something:</p>

<pre>    my $phones = $user-&gt;phones;
    while ( my $phone = $phones-&gt;next ) {
        ...
    }
</pre>
<p>From a phone record you can get its owner or change it:</p>

<pre>    my $user_object = $phone-&gt;user;
    my $user_id = $phone-&gt;user_id;
    $phone-&gt;set_user( $new_owner_object );
    $phone-&gt;set_user( 123 );    # using id
    $phone-&gt;set_user_id( 123 ); # the same, but only using id
</pre> <h3>refers_to</h3>
<p>Synonym for &quot;references&quot;.</p> <h3>by</h3>
<p>Helper for &quot;references&quot;. Used to specify what column name should be used in the referenced model. See the documentation for &quot;references&quot;.</p> <h3>type</h3>
<p>type passed to our database abstraction layer, which should resolve it to a database-specific type. Correct usage is &quot;type is 'text'&quot;.</p>
<p>Currently type is passed directly to the database. There is no intermediary mapping from abstract type names to database specific types.</p>
<p>The impact of this is that not all column types are portable between databases. For example blobs have different names between mysql and postgres.</p> <h3>default</h3>
<p>Give a default value for the column. Correct usage is &quot;default is 'foo'&quot;.</p> <h3>literal</h3>
<p>Used for default values, to connote that they should not be quoted before being supplied as the default value for the column. Correct usage is &quot;default is literal 'now()'&quot;.</p> <h3>validator</h3>
<p>Defines a subroutine which returns a true value only for valid values this column can have. Correct usage is &quot;validator is \&amp;foo&quot;.</p> <h3>immutable</h3>
<p>States that this column is not writable. This is useful for properties that are set at creation time but not modifiable thereafter, like 'created by'. Correct usage is &quot;is immutable&quot;.</p> <h3>unreadable</h3>
<p>States that this column is not directly readable by the application using &quot;$record-&gt;column&quot;; this is useful for password columns and the like. The data is still accessible via &quot;$record-&gt;_value('')&quot;. Correct usage is &quot;is unreadable&quot;.</p> <h3>max_length</h3>
<p>Sets a maximum max_length to store in the database; values longer than this are truncated before being inserted into the database, using Jifty::DBI::Filter::Truncate. Note that this is in <b>bytes</b>, not <b>characters</b>. Correct usage is &quot;max_length is 42&quot;.</p> <h3>mandatory</h3>
<p>Mark as a required column. May be used for generating user interfaces. Correct usage is &quot;is mandatory&quot;.</p> <h3>not_null</h3>
<p>Same as &quot;mandatory&quot;. This is deprecated. Correct usage would be &quot;is not_null&quot;.</p> <h3>autocompleted</h3>
<p>Mark as an autocompleted column. May be used for generating user interfaces. Correct usage is &quot;is autocompleted&quot;.</p> <h3>distinct</h3>
<p>Declares that a column should only have distinct values. This currently is implemented via database queries prior to updates and creates instead of constraints on the database columns themselves. This is because there is no support for distinct columns implemented in DBIx::DBSchema at this time. Correct usage is &quot;is distinct&quot;.</p> <h3>virtual</h3>
<p>Used to declare that a column references a collection, which hides it from many parts of Jifty. You probably do not want to set this manually, use &quot;references&quot; instead.</p> <h3>computed</h3>
<p>Declares that a column is not backed by an actual column in the database, but is instead computed on-the-fly using a method written by the application author. Such columns cannot (yet) be used in searching, sorting, and so on, only inspected on an individual record.</p> <h3>sort_order</h3>
<p>Declares an integer sort value for this column. By default, Jifty will sort columns in the order they are defined.</p> <h3>order</h3>
<p>Alias for &quot;sort_order&quot;.</p> <h3>input_filters</h3>
<p>Sets a list of input filters on the data. Correct usage is &quot;input_filters are 'Jifty::DBI::Filter::DateTime'&quot;. See Jifty::DBI::Filter.</p> <h3>output_filters</h3>
<p>Sets a list of output filters on the data. Correct usage is &quot;output_filters are 'Jifty::DBI::Filter::DateTime'&quot;. See Jifty::DBI::Filter. You usually don't need to set this, as the output filters default to the input filters in reverse order.</p> <h3>filters</h3>
<p>Sets a list of filters on the data. These are applied when reading <b>and</b> writing to the database. Correct usage is &quot;filters are 'Jifty::DBI::Filter::DateTime'&quot;. See Jifty::DBI::Filter. In actuality, this is the exact same as &quot;input_filters&quot;, since output filters default to the input filters, reversed.</p> <h3>since</h3>
<p>What application version this column was last changed. Correct usage is &quot;since '0.1.5'&quot;.</p> <h3>till</h3>
<p>The version after this column was supported. The column is not available in the version named, but would have been in the version immediately prior.</p>
<p>Correct usage is &quot;till '0.2.5'&quot;. This indicates that the column is not available in version 0.2.5, but was available in 0.2.4. The value specified for &quot;since&quot; must be less than this version.</p> <h3>valid_values</h3>
<p>A list of valid values for this column. Jifty will use this to automatically construct a validator for you. This list may also be used to generate the user interface. Correct usage is &quot;valid_values are qw/foo bar baz/&quot;.</p>
<p>If you want to display different values than are stored in the DB you can pass a list of hashrefs, each containing two keys, display and value.</p>

<pre> valid_values are
  { display =&gt; 'Blue', value =&gt; 'blue' },
  { display =&gt; 'Red', value =&gt; 'red' }
</pre> <h3>valid</h3>
<p>Alias for &quot;valid_values&quot;.</p> <h3>label</h3>
<p>Designates a human-readable label for the column, for use in user interfaces. Correct usage is &quot;label is 'Your foo value'&quot;.</p> <h3>hints</h3>
<p>A sentence or two to display in long-form user interfaces about what might go in this column. Correct usage is &quot;hints is 'Used by the frobnicator to do strange things'&quot;.</p> <h3>display_length</h3>
<p>The displayed length of form fields. Though you may be able to fit 500 characters in the field, you would not want to display an HTML form with a size 500 input box.</p> <h3>render_as</h3>
<p>Used in user interface generation to know how to render the column.</p>
<p>The values for this attribute are the same as the names of the modules under Jifty::Web::Form::Field, i.e.</p>
<ul> <li>Button</li> <li>Checkbox</li> <li>Combobox</li> <li>Date</li> <li>Hidden</li> <li>InlineButton</li> <li>Password</li> <li>Radio</li> <li>Select</li> <li>Textarea</li> <li>Upload</li> <li>Unrendered</li>
</ul>
<p>You may also use the same names with the initial character in lowercase.</p>
<p>The &quot;Unrendered&quot; may seem counter-intuitive, but is there to allow for internal fields that should not actually be displayed.</p>
<p>If these don't meet your needs, you can write your own subclass of Jifty::Web::Form::Field. See the documentation for that module.</p> <h3>render</h3>
<p>Alias for &quot;render_as&quot;.</p> <h3>indexed</h3>
<p>An index will be built on this column Correct usage is &quot;is indexed&quot;</p>     <h2>COPYRIGHT &amp; LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
