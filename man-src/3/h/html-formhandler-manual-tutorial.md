---
title: "HTML::FormHandler::Manual::Tutorial(3)"
name: "html-formhandler-manual-tutorial"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-tutorial/"
description: "HTML::FormHandler::Manual::Tutorial – how to use FormHandler with Catalyst"
---

<p>HTML::FormHandler::Manual::Tutorial – how to use FormHandler with Catalyst</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>A tutorial for beginners to HTML::FormHandler</p><h2>Using HTML::FormHandler with Catalyst</h2>
<p>This tutorial demonstrates how you can use HTML::FormHandler to manage forms, validate form input, and interface your forms with the database.</p> <h2>Installation</h2>
<p>Use CPAN to install HTML::FormHandler</p> <h2>Use the Tutorial application</h2>
<p>We'll use the files that were created in the Catalyst::Manual::Tutorial, in order to concentrate on just the bits where HTML::FormHandler is useful. You can download a tar file of the tutorial files from the Catalyst code repository. (See Catalyst::Manual::Tutorial::Intro.)</p> <h3>Create an HTML::FormHandler form</h3>
<p>Untar the tutorial and make a lib/MyApp/Form directory. In that directory create the file Book.pm.</p>

<pre>   package MyApp::Form::Book;
   use utf8; # if using non-latin1 languages
   use HTML::FormHandler::Moose;
   extends 'HTML::FormHandler::Model::DBIC';
   has '+item_class' =&gt; ( default =&gt; 'Book' );
   has_field 'title' =&gt; ( type =&gt; 'Text' );
   has_field 'rating' =&gt; ( type =&gt; 'Integer' );
   has_field 'authors' =&gt; ( type =&gt; 'Multiple', label_column =&gt; 'last_name' );
   has_field 'submit' =&gt; ( type =&gt; 'Submit', value =&gt; 'Submit' );
   no HTML::FormHandler::Moose;
   1;
</pre>
<p>This is your Form class. The form initializes the 'item_class' to the source name of your DBIx::Class result class. The form's fields are defined with the 'has_field' sugar, or in a 'field_list'. The names of the fields should match a column, relationship, or other accessor in your DBIx::Class result class.</p>
<p>The basic fields have only a 'type', such as 'Text', or 'Integer'. These types are actually the names of HTML::FormHandler::Field classes. 'Text' and 'Integer' are types that are provided by HTML::FormHandler, in HTML::FormHandler::Field::Text and HTML::FormHandler::Field::Integer.</p>
<p>The 'Multiple' type will allow you to easily create a multiple select list from the 'authors' relationship. The 'label_column' attribute must be defined because the column in the 'authors' table which is used to create the select list does not have the default column name ('name').</p>
<p>The 'submit' field is necessary if you are going to use FormHandler to render your form. It wouldn't be necessary for hand-built templates or HTML.</p>
<p>Eventually you will want to create your own field classes, but for this simple form the default types are adequate.</p> <h3>Connect HTML::FormHandler to your controller</h3>
<p>Edit lib/MyApp/Controller/Books.pm. Add use Moose:</p>

<pre>    use Moose;
    BEGIN { extends 'Catalyst::Controller' }
    use MyApp::Form::Book;
</pre>
<p>Create an attribute to hold your form:</p>

<pre>   has 'form' =&gt; ( isa =&gt; 'MyApp::Form::Book', is =&gt; 'rw',
       lazy =&gt; 1, default =&gt; sub { MyApp::Form::Book-&gt;new } );
</pre> <h3>Add Action to Display and Save the Form</h3>
<p>In &quot;lib/MyApp/Controller/Books.pm&quot; add the following method:</p>

<pre>    sub edit : Local {
        my ( $self, $c, $book_id ) = @_;
        $c-&gt;stash( template =&gt; 'books/edit.tt2',
                   form =&gt; $self-&gt;form );
        # Validate and insert/update database
        return unless $self-&gt;form-&gt;process( item_id =&gt; $book_id,
           params =&gt; $c-&gt;req-&gt;parameters,
           schema =&gt; $c-&gt;model('DB')-&gt;schema );
        # Form validated, return to the books list
        $c-&gt;flash-&gt;{status_msg} = 'Book saved';
        $c-&gt;res-&gt;redirect($c-&gt;uri_for('list'));
    }
</pre>
<p>This will handle both creating new books, and updating old books. If $book_id is undefined, then HTML::FormHandler will create a new book from your form. If you pass in a DBIx::Class row object instead of a primary key, you don't need to specify the schema.</p> <h3>Render the form</h3>
<p>Save a copy of &quot;root/src/books/edit.tt2&quot; and create a new file that contains only:</p>

<pre>   [% form.render %]
</pre> <h3>Alternative hand-built Template for the form (optional)</h3>
<p>Although the automatic rendering works well, sometimes it's necessary to hand build HTML. This section contains an example of a Template Toolkit template that may be used to display a FormHandler form.</p>
<p>In some cases, you might want to use the rendering for just the field and build custom divs or tables or whatever around it:</p>

<pre>  &lt;div class=&quot;mycustomclass&quot;&gt;
  [% form.render_field('book') %]
  &lt;/div&gt;
</pre>
<p>If you don't want to play with HTML at this point, you can skip ahead to the next section.</p>
<p>You could also use TT macros to do pretty sophisticated template generation. But for now, we'll stick to a straightforward TT template:</p>
<p>Delete the single statement in &quot;root/src/books/edit.tt2&quot;, and enter or copy the following:</p>

<pre>   [% META title = 'Book Form' %]
   [% FOR field IN form.error_fields %]
     [% FOR error IN field.errors %]
       &lt;p&gt;&lt;span class=&quot;error&quot; id=&quot;error&quot;&gt;
          [% field.label _ ': ' _ error %] &lt;/span&gt;&lt;/p&gt;
     [% END %]
   [% END %]
   &lt;form name=&quot;[% form.name %]&quot;
         action=&quot;[% c.uri_for('edit', form.item_id) %]&quot;
         method=&quot;post&quot;&gt;
   &lt;p&gt;
   [% f = form.field('title') %]
   &lt;label class=&quot;label&quot; for=&quot;[% f.name %]&quot;&gt;[% f.label %]:&lt;/label&gt;
   &lt;input type=&quot;text&quot; name=&quot;[% f.name %]&quot; id=&quot;[% f.name %]&quot; value=&quot;[% f.fif %]&quot;&gt;
   &lt;/p&gt;
   &lt;p&gt;
   [% f = form.field('rating') %]
   &lt;label class=&quot;label&quot; for=&quot;[% f.name %]&quot;&gt;[% f.label %]:&lt;/label&gt;
   &lt;input type=&quot;text&quot; name=&quot;[% f.name %]&quot; id=&quot;[% f.name %]&quot; %] value=&quot;[% f.fif %]&quot;&gt;
   &lt;/p&gt;
   &lt;p&gt;
   [% f = form.field('authors') %]
   &lt;label class=&quot;label&quot; for=&quot;[% f.name %]&quot;&gt;[% f.label %]:&lt;/label&gt;
   &lt;select name=&quot;[% f.name %]&quot; multiple=&quot;multiple&quot; size=&quot;[% f.size %]&quot;&gt;
     [% FOR option IN f.options %]
       &lt;option value=&quot;[% option.value %]&quot;
         [% FOREACH selval IN f.fif %]
             [% IF selval == option.value %]selected=&quot;selected&quot;[% END %]
         [% END %]&gt;
       [% option.label | html %]&lt;/option&gt;
     [% END %]
   &lt;/select&gt;
   &lt;/p&gt;
   &lt;input class=&quot;button&quot; name=&quot;submit&quot; type=&quot;submit&quot; value=&quot;Submit&quot; /&gt;
   &lt;/form&gt;
   &lt;p&gt;&lt;a href=&quot;[% c.uri_for('list') %]&quot;&gt;Return to book list&lt;/a&gt;&lt;/p&gt;
</pre> <h3>Add links to access create and update actions</h3>
<p>Add a link to root/src/books/list.tt2 to allow you to edit an existing book, by changing the last &lt;td&gt; cell in the book list:</p>

<pre>   &lt;td&gt;
      &lt;a href=&quot;[% c.uri_for('delete', book.id) %]&quot;&gt;Delete&lt;/a&gt;|
      &lt;a href=&quot;[% c.uri_for('edit', book.id) %]&quot;&gt;Edit&lt;/a&gt;
   &lt;/td&gt;
</pre>
<p>Change the link to create a book at the bottom of the file:</p>

<pre>    &lt;p&gt;
      &lt;a href=&quot;[% c.uri_for('edit') %]&quot;&gt;Create book&lt;/a&gt;
    &lt;/p&gt;
</pre> <h3>Test the HTML::FormHandler Create Form</h3>
<p>Start up the server for MyApp:</p>

<pre>    $ script/myapp_server.pl
</pre>
<p>(You'll need to login with test01/mypass if you're using the packaged tutorial.) Click the new &quot;Create book&quot; link at the bottom to display the form. Fill in the fields and click submit. You should be returned to the Book List page with a &quot;Book saved&quot; message.</p>
<p>Magic! A new book has been created and saved to the database with very little code in your controller.</p>
<p>Click on the 'edit' links, and edit the existing books. Changes should be saved and displayed properly. Try to add an alphabetic character to the rating field. You should get an error message.</p> <h3>Add additional attributes to your form's fields</h3>
<p>We'll add a couple of 'label' attributes to the fields:</p>

<pre>   has_field 'title' =&gt; ( type =&gt; 'Text', label =&gt; 'Title of a Book' );
   has_field 'rating' =&gt; ( type =&gt; 'Integer', label =&gt; 'Rating (1-5)' );
   has_field 'authors' =&gt; ( type =&gt; 'Multiple', label_column =&gt; 'last_name' );
</pre>
<p>If you want a new attribute in your fields, it's very easy to add it to your custom Field classes.</p>

<pre>   package MyApp::Form::Field::Extra;
   use Moose;
   extends 'HTML::FormHandler::Field';
   has 'my_attribute' =&gt; ( isa =&gt; Str, is =&gt; 'ro' );
   1;
</pre>
<p>Now if your Field classes inherit from this, you can have a 'my_attribute' attribute for all your fields. Or use a Moose role instead of inheritance.</p>
<p>You can also add attributes to the base FormHandler field class using Moose. This technique is described in HTML::FormHandler::Manual::Cookbook.</p> <h2>HTML::FormHandler Validation</h2>
<p>Now we'll add more validation to ensure that users are entering correct data.</p>
<p>Update the fields in the form file:</p>

<pre>   has_field 'title' =&gt; ( type =&gt; 'Text', label =&gt; 'Title of a Book',
      required =&gt; 1, size =&gt; 40, minlength =&gt; 5 );
   has_field 'rating' =&gt; ( type =&gt; 'Integer', label =&gt; 'Rating (1-5)',
      required =&gt; 1, messages =&gt; { required =&gt; 'You must rate the book' },
      range_start =&gt; 1, range_end =&gt; 5 );
   has_field 'authors' =&gt; ( type =&gt; 'Multiple', label_column =&gt; 'last_name',
      required =&gt; 1 );
</pre>
<p>We've made all the fields required. We added 'size' and 'minlength' attributes to the 'title' field. These are attributes of the 'Text' Field, which will use them to validate. We've added 'range_start' and 'range_end' attributes to the 'rating' field. Numbers entered in the form will be checked to make sure they fall within the defined range. (Another option would have been to use the 'IntRange' field type, which makes it easy to create a select list of numbers.)</p> <h3>Add customized validation</h3>
<p>You can create a Field class for validation that will be performed on more than one field, but it is easy to perform custom validation on a per-field basis.</p>
<p>This form doesn't really require any customized validation, so we'll add a silly field constraint. Add the following to the form:</p>

<pre>   sub validate_title {
      my ( $self, $field ) = @_;
      $field-&gt;add_error(&quot;The word \'Rainbows\' is not allowed in titles&quot;)
         if ( $field-&gt;value =~ /Rainbows/ );
   }
</pre>
<p>You can also apply Moose constraints and transforms. Validation can also be performed in a form 'validate_&lt;field_name' method, in a 'validate_model' routine, and in a custom field class. You can validate that the field is unique, or use a dependency list to make more fields required if one is updated.</p> <h3>Check out the validation</h3>
<p>Restart the development server, login, and try adding books with various errors: title length less than 5 or more than 40, rating above 5, leaving out a particular field. Create a book with 'Rainbows' in the title.</p>
<p>You should get error messages for every error.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
