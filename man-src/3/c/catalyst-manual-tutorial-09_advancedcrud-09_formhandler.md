---
title: "Catalyst::Manual::Tutorial::09_AdvancedCRUD::09_FormHandler(3)"
name: "catalyst-manual-tutorial-09_advancedcrud-09_formhandler"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-tutorial-09_advancedcrud-09_formhandler/"
description: "Catalyst::Manual::Tutorial::09_AdvancedCRUD::09_FormHandler – Catalyst Tutorial - Chapter 9: Advanced CRUD - FormHandler"
---

<p>Catalyst::Manual::Tutorial::09_AdvancedCRUD::09_FormHandler – Catalyst Tutorial - Chapter 9: Advanced CRUD - FormHandler</p> <h2>OVERVIEW</h2>
<p>This is <b>Chapter 9 of 10</b> for the Catalyst tutorial.</p>
<p>Tutorial Overview</p>
<dl> 
<dt>1.</dt> 
<dd>Introduction</dd> 
<dt>2.</dt> 
<dd>Catalyst Basics</dd> 
<dt>3.</dt> 
<dd>More Catalyst Basics</dd> 
<dt>4.</dt> 
<dd>Basic CRUD</dd> 
<dt>5.</dt> 
<dd>Authentication</dd> 
<dt>6.</dt> 
<dd>Authorization</dd> 
<dt>7.</dt> 
<dd>Debugging</dd> 
<dt>8.</dt> 
<dd>Testing</dd> 
<dt>9.</dt> 
<dd><b>09_Advanced CRUD::09_FormHandler</b></dd> 
<dt>10.</dt> 
<dd>Appendices</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This portion of the tutorial explores HTML::FormHandler and how it can be used to manage forms, perform validation of form input, and save and restore data to or from the database. This was written using HTML::FormHandler version 0.28001.</p>
<p>See Catalyst::Manual::Tutorial::09_AdvancedCRUD for additional form management options other than HTML::FormHandler.</p> <h2>Install HTML::FormHandler</h2>
<p>Use the following command to install HTML::FormHandler::Model::DBIC directly from CPAN:</p>

<pre>    sudo cpan HTML::FormHandler::Model::DBIC
</pre>
<p>It will install HTML::FormHandler as a prerequisite.</p>
<p>Also, add:</p>

<pre>    requires 'HTML::FormHandler::Model::DBIC';
</pre>
<p>to your <i>Makefile.PL</i>.</p> <h2>HTML::FormHandler FORM CREATION</h2>
<p>This section looks at how HTML::FormHandler can be used to add additional functionality to the manually created form from Chapter 4.</p> <h3>Using FormHandler in your controllers</h3>
<p>FormHandler doesn't have a Catalyst base controller, because interfacing to a form is only a couple of lines of code.</p> <h3>Create a Book Form</h3>
<p>Create the directory <i>lib/MyApp/Form</i>. Create <i>lib/MyApp/Form/Book.pm</i>:</p>

<pre>    package MyApp::Form::Book;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler::Model::DBIC';
    use namespace::autoclean;
    has '+item_class' =&gt; ( default =&gt;'Books' );
    has_field 'title';
    has_field 'rating' =&gt; ( type =&gt; 'Integer' );
    has_field 'authors' =&gt; ( type =&gt; 'Multiple', label_column =&gt; 'last_name' );
    has_field 'submit' =&gt; ( type =&gt; 'Submit', value =&gt; 'Submit' );
    __PACKAGE__-&gt;meta-&gt;make_immutable;
    1;
</pre> <h3>Add Action to Display and Save the Form</h3>
<p>At the top of the <i>lib/MyApp/Controller/Books.pm</i> add:</p>

<pre>   use MyApp::Form::Book;
</pre>
<p>Add the following methods:</p>

<pre>    =head2 create
    Use HTML::FormHandler to create a new book
    =cut
    sub create : Chained('base') PathPart('create') Args(0) {
        my ($self, $c ) = @_;
        my $book = $c-&gt;model('DB::Book')-&gt;new_result({});
        return $self-&gt;form($c, $book);
    }
    =head2 form
    Process the FormHandler book form
    =cut
    sub form {
        my ( $self, $c, $book ) = @_;
        my $form = MyApp::Form::Book-&gt;new;
        # Set the template
        $c-&gt;stash( template =&gt; 'books/form.tt2', form =&gt; $form );
        $form-&gt;process( item =&gt; $book, params =&gt; $c-&gt;req-&gt;params );
        return unless $form-&gt;validated;
        # Set a status message for the user &amp; return to books list
        $c-&gt;response-&gt;redirect($c-&gt;uri_for($self-&gt;action_for('list'),
            {mid =&gt; $c-&gt;set_status_msg(&quot;Book created&quot;)}));
    }
</pre>
<p>These two methods could be combined at this point, but we'll use the 'form' method later when we implement 'edit'.</p> <h3>Create a Template Page To Display The Form</h3>
<p>Open <i>root/src/books/form.tt2</i> in your editor and enter the following:</p>

<pre>    [% META title = 'Create/Update Book' %]
    [%# Render the HTML::FormHandler Form %]
    [% form.render %]
    &lt;p&gt;&lt;a href=&quot;[% c.uri_for(c.controller.action_for('list')) %]&quot;&gt;Return to book list&lt;/a&gt;&lt;/p&gt;
</pre> <h3>Add Link for Create</h3>
<p>Open <i>root/src/books/list.tt2</i> in your editor and add the following to the bottom of the existing file:</p>

<pre>    ...
    &lt;p&gt;
        HTML::FormHandler:
        &lt;a href=&quot;[% c.uri_for(c.controller.action_for('create')) %]&quot;&gt;Create&lt;/a&gt;
    &lt;/p&gt;
</pre>
<p>This adds a new link to the bottom of the book list page that we can use to easily launch our HTML::FormHandler-based form.</p> <h3>Test The HTML::FormHandler Create Form</h3>
<p>Press &quot;Ctrl-C&quot; to kill the previous server instance (if it's still running) and restart it:</p>

<pre>    $ script/myapp_server.pl
</pre>
<p>Login as &quot;test01&quot; (password: mypass). Once at the Book List page, click the new HTML::Formhandler &quot;Create&quot; link at the bottom to display the form. Fill in the following values:</p>

<pre>    Title  = &quot;Internetworking with TCP/IP Vol. II&quot;
    Rating = &quot;4&quot;
    Author = &quot;Comer&quot;
</pre>
<p>Click the Submit button, and you will be returned to the Book List page with a &quot;Book created&quot; status message displayed.</p>
<p>Note that because the 'Author' column is a Select list, only the authors in the database can be entered. The 'ratings' field will only accept integers.</p> <h3>Add Constraints</h3>
<p>Open <i>lib/MyApp/Form/Book.pm</i> in your editor.</p>
<p>Restrict the title size and make it required:</p>

<pre>   has_field 'title' =&gt; ( minlength =&gt; 5, maxlength =&gt; 40, required =&gt; 1 );
</pre>
<p>Add range constraints to the 'rating' field:</p>

<pre>   has_field 'rating' =&gt; ( type =&gt; 'Integer', range_start =&gt; 1, range_end =&gt; 5 );
</pre>
<p>The 'authors' relationship is a 'many-to-many' pseudo-relation, so this field can be set to Multiple to allow the selection of multiple authors; also, make it required:</p>

<pre>   has_field 'authors' =&gt; ( type =&gt; 'Multiple', label_column =&gt; 'last_name',
                            required =&gt; 1 );
</pre>
<p>Note: FormHandler automatically strips whitespace at the beginning and end of fields. If you want some other kind of stripping (or none) you can specify it explicitly; see HTML::FormHandler::Manual.</p> <h3>Try Out the Updated Form</h3>
<p>Press &quot;Ctrl-C&quot; to kill the previous server instance (if it's still running) and restart it:</p>

<pre>    $ script/myapp_server.pl
</pre>
<p>Make sure you are still logged in as &quot;test01&quot; and try adding a book with various errors: title less than 5 characters, non-numeric rating, a rating of 0 or 6, etc. Also try selecting one, two, and zero authors.</p> <h3>Create the 'edit' method</h3>
<p>Edit <i>lib/MyApp/Controller/Books.pm</i> and add the following method:</p>

<pre>    =head2 edit
    Edit an existing book with  FormHandler
    =cut
    sub edit : Chained('object') PathPart('edit') Args(0) {
        my ( $self, $c ) = @_;
        return $self-&gt;form($c, $c-&gt;stash-&gt;{object});
    }
</pre>
<p>Update the <i>root/src/books/list.tt2</i>, adding an 'edit' link below the &quot;Delete&quot; link to use the FormHandler edit method:</p>

<pre>    &lt;td&gt;
        [% # Add a link to delete a book %]
        &lt;a href=&quot;[% c.uri_for(c.controller.action_for('delete'), [book.id]) %]&quot;&gt;Delete&lt;/a&gt;
        [% # Add a link to edit a book %]
        &lt;a href=&quot;[% c.uri_for(c.controller.action_for('edit'), [book.id]) %]&quot;&gt;Edit&lt;/a&gt;
    &lt;/td&gt;
</pre> <h3>Try Out the Edit/Update Feature</h3>
<p>Press &quot;Ctrl-C&quot; to kill the previous server instance (if it's still running) and restart it:</p>

<pre>    $ script/myapp_server.pl
</pre>
<p>Make sure you are still logged in as &quot;test01&quot; and go to the &lt;http://localhost:3000/books/list&gt; URL in your browser. Click the &quot;Edit&quot; link next to &quot;Internetworking with TCP/IP Vol. II&quot;, change the rating to a 3, the &quot;II&quot; at end of the title to the number &quot;2&quot;, add Stevens as a co-author (control-click), and click Submit. You will then be returned to the book list with a &quot;Book edited&quot; message at the top in green. Experiment with other edits to various books.</p> <h3>See additional documentation on FormHandler</h3>
<p>HTML::FormHandler::Manual</p>
<p>HTML::FormHandler</p>

<pre>   #formhandler on irc.perl.org
   mailing list: http://groups.google.com/group/formhandler
   code: http://github.com/gshank/html-formhandler/tree/master
</pre> <h2>AUTHOR</h2>
<p>Gerda Shank, &quot;gshank@cpan.org&quot;</p>
<p>Copyright 2009, Gerda Shank, Perl Artistic License</p>
