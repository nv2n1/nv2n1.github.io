---
title: "Catalyst::Manual::Tutorial::04_BasicCRUD(3)"
name: "catalyst-manual-tutorial-04_basiccrud"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-tutorial-04_basiccrud/"
description: "Catalyst::Manual::Tutorial::04_BasicCRUD – Catalyst Tutorial - Chapter 4: Basic CRUD"
---

<p>Catalyst::Manual::Tutorial::04_BasicCRUD – Catalyst Tutorial - Chapter 4: Basic CRUD</p> <h2>OVERVIEW</h2>
<p>This is <b>Chapter 4 of 10</b> for the Catalyst tutorial.</p>
<p>Tutorial Overview</p>
<dl> 
<dt>1.</dt> 
<dd>Introduction</dd> 
<dt>2.</dt> 
<dd>Catalyst Basics</dd> 
<dt>3.</dt> 
<dd>More Catalyst Basics</dd> 
<dt>4.</dt> 
<dd><b>04_Basic CRUD</b></dd> 
<dt>5.</dt> 
<dd>Authentication</dd> 
<dt>6.</dt> 
<dd>Authorization</dd> 
<dt>7.</dt> 
<dd>Debugging</dd> 
<dt>8.</dt> 
<dd>Testing</dd> 
<dt>9.</dt> 
<dd>Advanced CRUD</dd> 
<dt>10.</dt> 
<dd>Appendices</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This chapter of the tutorial builds on the fairly primitive application created in Chapter 3 to add basic support for Create, Read, Update, and Delete (CRUD) of &quot;Book&quot; objects. Note that the 'list' function in Chapter 3 already implements the Read portion of CRUD (although Read normally refers to reading a single object; you could implement full Read functionality using the techniques introduced below). This section will focus on the Create and Delete aspects of CRUD. More advanced capabilities, including full Update functionality, will be addressed in Chapter 9.</p>
<p>Although this chapter of the tutorial will show you how to build CRUD functionality yourself, another option is to use a &quot;CRUD builder&quot; type of tool to automate the process. You get less control, but it can be quick and easy. For example, see Catalyst::Plugin::AutoCRUD, CatalystX::CRUD, and CatalystX::CRUD::YUI.</p>
<p>Source code for the tutorial in included in the <i>/home/catalyst/Final</i> directory of the Tutorial Virtual machine (one subdirectory per chapter). There are also instructions for downloading the code in Catalyst::Manual::Tutorial::01_Intro.</p> <h2>FORMLESS SUBMISSION</h2>
<p>Our initial attempt at object creation will utilize the &quot;URL arguments&quot; feature of Catalyst (we will employ the more common form-based submission in the sections that follow).</p> <h3>Include a Create Action in the Books Controller</h3>
<p>Edit <i>lib/MyApp/Controller/Books.pm</i> and enter the following method:</p>

<pre>    =head2 url_create
    Create a book with the supplied title, rating, and author
    =cut
    sub url_create :Local {
        # In addition to self &amp; context, get the title, rating, &amp;
        # author_id args from the URL.  Note that Catalyst automatically
        # puts extra information after the &quot;/&lt;controller_name&gt;/&lt;action_name/&quot;
        # into @_.  The args are separated  by the '/' char on the URL.
        my ($self, $c, $title, $rating, $author_id) = @_;
        # Call create() on the book model object. Pass the table
        # columns/field values we want to set as hash values
        my $book = $c-&gt;model('DB::Book')-&gt;create({
                title  =&gt; $title,
                rating =&gt; $rating
            });
        # Add a record to the join table for this book, mapping to
        # appropriate author
        $book-&gt;add_to_book_authors({author_id =&gt; $author_id});
        # Note: Above is a shortcut for this:
        # $book-&gt;create_related('book_authors', {author_id =&gt; $author_id});
        # Assign the Book object to the stash for display and set template
        $c-&gt;stash(book     =&gt; $book,
                  template =&gt; 'books/create_done.tt2');
        # Disable caching for this page
        $c-&gt;response-&gt;header('Cache-Control' =&gt; 'no-cache');
    }
</pre>
<p>Notice that Catalyst takes &quot;extra slash-separated information&quot; from the URL and passes it as arguments in @_ (as long as the number of arguments is not &quot;fixed&quot; using an attribute like :Args(0)). The &quot;url_create&quot; action then uses a simple call to the DBIC &quot;create&quot; method to add the requested information to the database (with a separate call to &quot;add_to_book_authors&quot; to update the join table). As do virtually all controller methods (at least the ones that directly handle user input), it then sets the template that should handle this request.</p>
<p>Also note that we are explicitly setting a &quot;no-cache&quot; &quot;Cache-Control&quot; header to force browsers using the page to get a fresh copy every time. You could even move this to a &quot;auto&quot; method in <i>lib/MyApp/Controller/Root.pm</i> and it would automatically get applied to every page in the whole application via a single line of code (remember from Chapter 3, that every &quot;auto&quot; method gets run in the Controller hierarchy).</p> <h3>Include a Template for the 'url_create' Action:</h3>
<p>Edit <i>root/src/books/create_done.tt2</i> and then enter:</p>

<pre>    [% # Use the TT Dumper plugin to Data::Dumper variables to the browser   -%]
    [% # Not a good idea for production use, though. :-)  'Indent=1' is      -%]
    [% # optional, but prevents &quot;massive indenting&quot; of deeply nested objects -%]
    [% USE Dumper(Indent=1) -%]
    [% # Set the page title.  META can 'go back' and set values in templates -%]
    [% # that have been processed 'before' this template (here it's updating -%]
    [% # the title in the root/src/wrapper.tt2 wrapper template).  Note that -%]
    [% # META only works on simple/static strings (i.e. there is no variable -%]
    [% # interpolation -- if you need dynamic/interpolated content in your   -%]
    [% # title, set &quot;$c-&gt;stash(title =&gt; $something)&quot; in the controller).     -%]
    [% META title = 'Book Created' %]
    [% # Output information about the record that was added.  First title.   -%]
    &lt;p&gt;Added book '[% book.title %]'
    [% # Then, output the last name of the first author -%]
    by '[% book.authors.first.last_name %]'
    [% # Then, output the rating for the book that was added -%]
    with a rating of [% book.rating %].&lt;/p&gt;
    [% # Provide a link back to the list page.  'c.uri_for' builds -%]
    [% # a full URI; e.g., 'http://localhost:3000/books/list'      -%]
    &lt;p&gt;&lt;a href=&quot;[% c.uri_for('/books/list') %]&quot;&gt;Return to list&lt;/a&gt;&lt;/p&gt;
    [% # Try out the TT Dumper (for development only!) -%]
    &lt;pre&gt;
    Dump of the 'book' variable:
    [% Dumper.dump(book) %]
    &lt;/pre&gt;
</pre>
<p>The TT &quot;USE&quot; directive allows access to a variety of plugin modules (TT plugins, that is, not Catalyst plugins) to add extra functionality to the base TT capabilities. Here, the plugin allows Data::Dumper &quot;pretty printing&quot; of objects and variables. Other than that, the rest of the code should be familiar from the examples in Chapter 3.</p> <h3>Try the 'url_create' Feature</h3>
<p>Make sure the development server is running with the &quot;-r&quot; restart option:</p>

<pre>    $ DBIC_TRACE=1 script/myapp_server.pl -r
</pre>
<p>Note that new path for &quot;/books/url_create&quot; appears in the startup debug output.</p>
<p>Next, use your browser to enter the following URL:</p>

<pre>    http://localhost:3000/books/url_create/TCPIP_Illustrated_Vol-2/5/4
</pre>
<p>Your browser should display &quot;Added book 'TCPIP_Illustrated_Vol-2' by 'Stevens' with a rating of 5.&quot; along with a dump of the new book model object as it was returned by DBIC. You should also see the following DBIC debug messages displayed in the development server log messages if you have DBIC_TRACE set:</p>

<pre>    INSERT INTO book (rating, title) VALUES (?, ?): `5', `TCPIP_Illustrated_Vol-2'
    INSERT INTO book_author (author_id, book_id) VALUES (?, ?): `4', `6'
</pre>
<p>The &quot;INSERT&quot; statements are obviously adding the book and linking it to the existing record for Richard Stevens. The &quot;SELECT&quot; statement results from DBIC automatically fetching the book for the &quot;Dumper.dump(book)&quot;.</p>
<p>If you then click the &quot;Return to list&quot; link, you should find that there are now six books shown (if necessary, Shift+Reload or Ctrl+Reload your browser at the &quot;/books/list&quot; page). You should now see the six DBIC debug messages similar to the following (where N=1-6):</p>

<pre>    SELECT author.id, author.first_name, author.last_name
        FROM book_author me  JOIN author author
        ON author.id = me.author_id WHERE ( me.book_id = ? ): 'N'
</pre> <h2>CONVERT TO A CHAINED ACTION</h2>
<p>Although the example above uses the same &quot;Local&quot; action type for the method that we saw in the previous chapter of the tutorial, there is an alternate approach that allows us to be more specific while also paving the way for more advanced capabilities. Change the method declaration for &quot;url_create&quot; in <i>lib/MyApp/Controller/Books.pm</i> you entered above to match the following:</p>

<pre>    sub url_create :Chained('/') :PathPart('books/url_create') :Args(3) {
        # In addition to self &amp; context, get the title, rating, &amp;
        # author_id args from the URL.  Note that Catalyst automatically
        # puts the first 3 arguments worth of extra information after the
        # &quot;/&lt;controller_name&gt;/&lt;action_name/&quot; into @_ because we specified
        # &quot;Args(3)&quot;.  The args are separated  by the '/' char on the URL.
        my ($self, $c, $title, $rating, $author_id) = @_;
        ...
</pre>
<p>This converts the method to take advantage of the Chained action/dispatch type. Chaining lets you have a single URL automatically dispatch to several controller methods, each of which can have precise control over the number of arguments that it will receive. A chain can essentially be thought of having three parts -- a beginning, a middle, and an end. The bullets below summarize the key points behind each of these parts of a chain:</p>
<dl> 
<dt>•</dt> 
<dd>Beginning</dd>
</dl> <ul> <li><b>Use &quot;</b><b>:Chained('/')</b><b>&quot; to start a chain</b></li> <li>Get arguments through CaptureArgs()</li> <li>Specify the path to match with PathPart()</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Middle</dd>
</dl> <ul> <li>Link to previous part of the chain with :Chained('_name_')</li> <li>Get arguments through CaptureArgs()</li> <li>Specify the path to match with PathPart()</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>End</dd>
</dl> <ul> <li>Link to previous part of the chain with :Chained('_name_')</li> <li><b>Do NOT get arguments through &quot;</b><b>CaptureArgs()</b><b>,&quot; use &quot;</b><b>Args()</b><b>&quot; instead to end a chain</b></li> <li>Specify the path to match with PathPart()</li>
</ul> 
<p>In our &quot;url_create&quot; method above, we have combined all three parts into a single method: :Chained('/') to start the chain, :PathPart('books/url_create') to specify the base URL to match, and :Args(3) to capture exactly three arguments and to end the chain.</p>
<p>As we will see shortly, a chain can consist of as many &quot;links&quot; as you wish, with each part capturing some arguments and doing some work along the way. We will continue to use the Chained action type in this chapter of the tutorial and explore slightly more advanced capabilities with the base method and delete feature below. But Chained dispatch is capable of far more. For additional information, see &quot;Action types&quot; in Catalyst::Manual::Intro, Catalyst::DispatchType::Chained, and the 2006 Advent calendar entry on the subject: &lt;http://www.catalystframework.org/calendar/2006/10&gt;.</p> <h3>Try the Chained Action</h3>
<p>If you look back at the development server startup logs from your initial version of the &quot;url_create&quot; method (the one using the &quot;:Local&quot; attribute), you will notice that it produced output similar to the following:</p>

<pre>    [debug] Loaded Path actions:
    .-------------------------------------+--------------------------------------.
    | Path                                | Private                              |
    +-------------------------------------+--------------------------------------+
    | /                                   | /default                             |
    | /                                   | /index                               |
    | /books                              | /books/index                         |
    | /books/list                         | /books/list                          |
    | /books/url_create                   | /books/url_create                    |
    '-------------------------------------+--------------------------------------'
</pre>
<p>When the development server restarts after our conversion to Chained dispatch, the debug output should change to something along the lines of the following:</p>

<pre>    [debug] Loaded Path actions:
    .-------------------------------------+--------------------------------------.
    | Path                                | Private                              |
    +-------------------------------------+--------------------------------------+
    | /                                   | /default                             |
    | /                                   | /index                               |
    | /books                              | /books/index                         |
    | /books/list                         | /books/list                          |
    '-------------------------------------+--------------------------------------'
    [debug] Loaded Chained actions:
    .-------------------------------------+--------------------------------------.
    | Path Spec                           | Private                              |
    +-------------------------------------+--------------------------------------+
    | /books/url_create/*/*/*             | /books/url_create                    |
    '-------------------------------------+--------------------------------------'
</pre>
<p>&quot;url_create&quot; has disappeared from the &quot;Loaded Path actions&quot; section but it now shows up under the newly created &quot;Loaded Chained actions&quot; section. And the &quot;/*/*/*&quot; portion clearly shows our requirement for three arguments.</p>
<p>As with our non-chained version of &quot;url_create&quot;, use your browser to enter the following URL:</p>

<pre>    http://localhost:3000/books/url_create/TCPIP_Illustrated_Vol-2/5/4
</pre>
<p>You should see the same &quot;Added book 'TCPIP_Illustrated_Vol-2' by 'Stevens' with a rating of 5.&quot; along with a dump of the new book model object. Click the &quot;Return to list&quot; link, and you should find that there are now seven books shown (two copies of <i>TCPIP_Illustrated_Vol-2</i>).</p> <h3>Refactor to Use a 'base' Method to Start the Chains</h3>
<p>Let's make a quick update to our initial Chained action to show a little more of the power of chaining. First, open <i>lib/MyApp/Controller/Books.pm</i> in your editor and add the following method:</p>

<pre>    =head2 base
    Can place common logic to start chained dispatch here
    =cut
    sub base :Chained('/') :PathPart('books') :CaptureArgs(0) {
        my ($self, $c) = @_;
        # Store the ResultSet in stash so it's available for other methods
        $c-&gt;stash(resultset =&gt; $c-&gt;model('DB::Book'));
        # Print a message to the debug log
        $c-&gt;log-&gt;debug('*** INSIDE BASE METHOD ***');
    }
</pre>
<p>Here we print a log message and store the DBIC ResultSet in &quot;$c-&gt;stash-&gt;{resultset}&quot; so that it's automatically available for other actions that chain off &quot;base&quot;. If your controller always needs a book ID as its first argument, you could have the base method capture that argument (with :CaptureArgs(1)) and use it to pull the book object with &quot;-&gt;find($id)&quot; and leave it in the stash for later parts of your chains to then act upon. Because we have several actions that don't need to retrieve a book (such as the &quot;url_create&quot; we are working with now), we will instead add that functionality to a common &quot;object&quot; action shortly.</p>
<p>As for &quot;url_create&quot;, let's modify it to first dispatch to &quot;base&quot;. Open up <i>lib/MyApp/Controller/Books.pm</i> and edit the declaration for &quot;url_create&quot; to match the following:</p>

<pre>    sub url_create :Chained('base') :PathPart('url_create') :Args(3) {
</pre>
<p>Once you save <i>lib/MyApp/Controller/Books.pm</i>, notice that the development server will restart and our &quot;Loaded Chained actions&quot; section will changed slightly:</p>

<pre>    [debug] Loaded Chained actions:
    .-------------------------------------+--------------------------------------.
    | Path Spec                           | Private                              |
    +-------------------------------------+--------------------------------------+
    | /books/url_create/*/*/*             | /books/base (0)                      |
    |                                     | =&gt; /books/url_create                 |
    '-------------------------------------+--------------------------------------'
</pre>
<p>The &quot;Path Spec&quot; is the same, but now it maps to two Private actions as we would expect. The &quot;base&quot; method is being triggered by the &quot;/books&quot; part of the URL. However, the processing then continues to the &quot;url_create&quot; method because this method &quot;chained&quot; off &quot;base&quot; and specified :PathPart('url_create') (note that we could have omitted the &quot;PathPart&quot; here because it matches the name of the method, but we will include it to make the logic as explicit as possible).</p>
<p>Once again, enter the following URL into your browser:</p>

<pre>    http://localhost:3000/books/url_create/TCPIP_Illustrated_Vol-2/5/4
</pre>
<p>The same &quot;Added book 'TCPIP_Illustrated_Vol-2' by 'Stevens' with a rating of 5.&quot; message and a dump of the new book object should appear. Also notice the extra &quot;INSIDE BASE METHOD&quot; debug message in the development server output from the &quot;base&quot; method. Click the &quot;Return to list&quot; link, and you should find that there are now eight books shown. (You may have a larger number of books if you repeated any of the &quot;create&quot; actions more than once. Don't worry about it as long as the number of books is appropriate for the number of times you added new books... there should be the original five books added via <i>myapp01.sql</i> plus one additional book for each time you ran one of the url_create variations above.)</p> <h2>MANUALLY BUILDING A CREATE FORM</h2>
<p>Although the &quot;url_create&quot; action in the previous step does begin to reveal the power and flexibility of both Catalyst and DBIC, it's obviously not a very realistic example of how users should be expected to enter data. This section begins to address that concern (but just barely, see Chapter 9 for better options for handling web-based forms).</p> <h3>Add Method to Display The Form</h3>
<p>Edit <i>lib/MyApp/Controller/Books.pm</i> and add the following method:</p>

<pre>    =head2 form_create
    Display form to collect information for book to create
    =cut
    sub form_create :Chained('base') :PathPart('form_create') :Args(0) {
        my ($self, $c) = @_;
        # Set the TT template to use
        $c-&gt;stash(template =&gt; 'books/form_create.tt2');
    }
</pre>
<p>This action simply invokes a view containing a form to create a book.</p> <h3>Add a Template for the Form</h3>
<p>Open <i>root/src/books/form_create.tt2</i> in your editor and enter:</p>

<pre>    [% META title = 'Manual Form Book Create' -%]
    &lt;form method=&quot;post&quot; action=&quot;[% c.uri_for('form_create_do') %]&quot;&gt;
    &lt;table&gt;
        &lt;tr&gt;&lt;td&gt;Title:&lt;/td&gt;&lt;td&gt;&lt;input type=&quot;text&quot; name=&quot;title&quot;&gt;&lt;/td&gt;&lt;/tr&gt;
        &lt;tr&gt;&lt;td&gt;Rating:&lt;/td&gt;&lt;td&gt;&lt;input type=&quot;text&quot; name=&quot;rating&quot;&gt;&lt;/td&gt;&lt;/tr&gt;
        &lt;tr&gt;&lt;td&gt;Author ID:&lt;/td&gt;&lt;td&gt;&lt;input type=&quot;text&quot; name=&quot;author_id&quot;&gt;&lt;/td&gt;&lt;/tr&gt;
    &lt;/table&gt;
    &lt;input type=&quot;submit&quot; name=&quot;Submit&quot; value=&quot;Submit&quot;&gt;
    &lt;/form&gt;
</pre>
<p>Note that we have specified the target of the form data as &quot;form_create_do&quot;, the method created in the section that follows.</p> <h3>Add a Method to Process Form Values and Update Database</h3>
<p>Edit <i>lib/MyApp/Controller/Books.pm</i> and add the following method to save the form information to the database:</p>

<pre>    =head2 form_create_do
    Take information from form and add to database
    =cut
    sub form_create_do :Chained('base') :PathPart('form_create_do') :Args(0) {
        my ($self, $c) = @_;
        # Retrieve the values from the form
        my $title     = $c-&gt;request-&gt;params-&gt;{title}     || 'N/A';
        my $rating    = $c-&gt;request-&gt;params-&gt;{rating}    || 'N/A';
        my $author_id = $c-&gt;request-&gt;params-&gt;{author_id} || '1';
        # Create the book
        my $book = $c-&gt;model('DB::Book')-&gt;create({
                title   =&gt; $title,
                rating  =&gt; $rating,
            });
        # Handle relationship with author
        $book-&gt;add_to_book_authors({author_id =&gt; $author_id});
        # Note: Above is a shortcut for this:
        # $book-&gt;create_related('book_authors', {author_id =&gt; $author_id});
        # Store new model object in stash and set template
        $c-&gt;stash(book     =&gt; $book,
                  template =&gt; 'books/create_done.tt2');
    }
</pre> <h3>Test Out The Form</h3>
<p>Notice that the server startup log reflects the two new chained methods that we added:</p>

<pre>    [debug] Loaded Chained actions:
    .-------------------------------------+--------------------------------------.
    | Path Spec                           | Private                              |
    +-------------------------------------+--------------------------------------+
    | /books/form_create                  | /books/base (0)                      |
    |                                     | =&gt; /books/form_create                |
    | /books/form_create_do               | /books/base (0)                      |
    |                                     | =&gt; /books/form_create_do             |
    | /books/url_create/*/*/*             | /books/base (0)                      |
    |                                     | =&gt; /books/url_create                 |
    '-------------------------------------+--------------------------------------'
</pre>
<p>Point your browser to &lt;http://localhost:3000/books/form_create&gt; and enter &quot;TCP/IP Illustrated, Vol 3&quot; for the title, a rating of 5, and an author ID of 4. You should then see the output of the same <i>create_done.tt2</i> template seen in earlier examples. Finally, click &quot;Return to list&quot; to view the full list of books.</p>
<p><b>Note:</b> Having the user enter the primary key ID for the author is obviously crude; we will address this concern with a drop-down list and add validation to our forms in Chapter 9.</p> <h2>A SIMPLE DELETE FEATURE</h2>
<p>Turning our attention to the Delete portion of CRUD, this section illustrates some basic techniques that can be used to remove information from the database.</p> <h3>Include a Delete Link in the List</h3>
<p>Edit <i>root/src/books/list.tt2</i> and update it to match the following (two sections have changed: 1) the additional '&lt;th&gt;Links&lt;/th&gt;' table header, and 2) the five lines for the Delete link near the bottom):</p>

<pre>    [% # This is a TT comment. -%]
    [%- # Provide a title -%]
    [% META title = 'Book List' -%]
    [% # Note That the '-' at the beginning or end of TT code  -%]
    [% # &quot;chomps&quot; the whitespace/newline at that end of the    -%]
    [% # output (use View Source in browser to see the effect) -%]
    [% # Some basic HTML with a loop to display books -%]
    &lt;table&gt;
    &lt;tr&gt;&lt;th&gt;Title&lt;/th&gt;&lt;th&gt;Rating&lt;/th&gt;&lt;th&gt;Author(s)&lt;/th&gt;&lt;th&gt;Links&lt;/th&gt;&lt;/tr&gt;
    [% # Display each book in a table row %]
    [% FOREACH book IN books -%]
        &lt;tr&gt;
            &lt;td&gt;[% book.title %]&lt;/td&gt;
            &lt;td&gt;[% book.rating %]&lt;/td&gt;
            &lt;td&gt;
                [% # NOTE: See Chapter 4 for a better way to do this!                      -%]
                [% # First initialize a TT variable to hold a list.  Then use a TT FOREACH -%]
                [% # loop in 'side effect notation' to load just the last names of the     -%]
                [% # authors into the list. Note that the 'push' TT vmethod doesn't return -%]
                [% # a value, so nothing will be printed here.  But, if you have something -%]
                [% # in TT that does return a value and you don't want it printed, you     -%]
                [% # 1) assign it to a bogus value, or                                     -%]
                [% # 2) use the CALL keyword to call it and discard the return value.      -%]
                [% tt_authors = [ ];
                  tt_authors.push(author.last_name) FOREACH author = book.authors %]
                [% # Now use a TT 'virtual method' to display the author count in parens   -%]
                [% # Note the use of the TT filter &quot;| html&quot; to escape dangerous characters -%]
                ([% tt_authors.size | html %])
                [% # Use another TT vmethod to join &amp; print the names &amp; comma separators   -%]
                [% tt_authors.join(', ') | html %]
            &lt;/td&gt;
            &lt;td&gt;
                [% # Add a link to delete a book %]
                &lt;a href=&quot;[%
                    c.uri_for(c.controller.action_for('delete'), [book.id]) %]&quot;&gt;Delete&lt;/a&gt;
            &lt;/td&gt;
        &lt;/tr&gt;
    [% END -%]
    &lt;/table&gt;
</pre>
<p>The additional code is obviously designed to add a new column to the right side of the table with a &quot;Delete&quot; &quot;button&quot; (for simplicity, links will be used instead of full HTML buttons; but, in practice, anything that modifies data should be handled with a form sending a POST request).</p>
<p>Also notice that we are using a more advanced form of &quot;uri_for&quot; than we have seen before. Here we use &quot;$c-&gt;controller-&gt;action_for&quot; to automatically generate a URI appropriate for that action based on the method we want to link to while inserting the &quot;book.id&quot; value into the appropriate place. Now, if you ever change :PathPart('delete') in your controller method to something like :PathPart('kill'), then your links will automatically update without any changes to your .tt2 template file. As long as the name of your method does not change (here, &quot;delete&quot;), then your links will still be correct. There are a few shortcuts and options when using action_for():</p>
<ul> <li>If you are referring to a method in the current controller, you can use &quot;$self-&gt;action_for('_method_name_')&quot;.</li> <li>If you are referring to a method in a different controller, you need to include that controller's name as an argument to controller(), as in &quot;$c-&gt;controller('_controller_name_')-&gt;action_for('_method_name_')&quot;.</li>
</ul>
<p><b>Note:</b> In practice you should <b>never</b> use a GET request to delete a record -- always use POST for actions that will modify data. We are doing it here for illustrative and simplicity purposes only.</p> <h3>Add a Common Method to Retrieve a Book for the Chain</h3>
<p>As mentioned earlier, since we have a mixture of actions that operate on a single book ID and others that do not, we should not have &quot;base&quot; capture the book ID, find the corresponding book in the database and save it in the stash for later links in the chain. However, just because that logic does not belong in &quot;base&quot; doesn't mean that we can't create another location to centralize the book lookup code. In our case, we will create a method called &quot;object&quot; that will store the specific book in the stash. Chains that always operate on a single existing book can chain off this method, but methods such as &quot;url_create&quot; that don't operate on an existing book can chain directly off base.</p>
<p>To add the &quot;object&quot; method, edit <i>lib/MyApp/Controller/Books.pm</i> and add the following code:</p>

<pre>    =head2 object
    Fetch the specified book object based on the book ID and store
    it in the stash
    =cut
    sub object :Chained('base') :PathPart('id') :CaptureArgs(1) {
        # $id = primary key of book to delete
        my ($self, $c, $id) = @_;
        # Find the book object and store it in the stash
        $c-&gt;stash(object =&gt; $c-&gt;stash-&gt;{resultset}-&gt;find($id));
        # Make sure the lookup was successful.  You would probably
        # want to do something like this in a real app:
        #   $c-&gt;detach('/error_404') if !$c-&gt;stash-&gt;{object};
        die &quot;Book $id not found!&quot; if !$c-&gt;stash-&gt;{object};
        # Print a message to the debug log
        $c-&gt;log-&gt;debug(&quot;*** INSIDE OBJECT METHOD for obj id=$id ***&quot;);
    }
</pre>
<p>Now, any other method that chains off &quot;object&quot; will automatically have the appropriate book waiting for it in &quot;$c-&gt;stash-&gt;{object}&quot;.</p> <h3>Add a Delete Action to the Controller</h3>
<p>Open <i>lib/MyApp/Controller/Books.pm</i> in your editor and add the following method:</p>

<pre>    =head2 delete
    Delete a book
    =cut
    sub delete :Chained('object') :PathPart('delete') :Args(0) {
        my ($self, $c) = @_;
        # Use the book object saved by 'object' and delete it along
        # with related 'book_author' entries
        $c-&gt;stash-&gt;{object}-&gt;delete;
        # Set a status message to be displayed at the top of the view
        $c-&gt;stash-&gt;{status_msg} = &quot;Book deleted.&quot;;
        # Forward to the list action/method in this controller
        $c-&gt;forward('list');
    }
</pre>
<p>This method first deletes the book object saved by the &quot;object&quot; method. However, it also removes the corresponding entry from the &quot;book_author&quot; table with a cascading delete.</p>
<p>Then, rather than forwarding to a &quot;delete done&quot; page as we did with the earlier create example, it simply sets the &quot;status_msg&quot; to display a notification to the user as the normal list view is rendered.</p>
<p>The &quot;delete&quot; action uses the context &quot;forward&quot; method to return the user to the book list. The &quot;detach&quot; method could have also been used. Whereas &quot;forward&quot; <i>returns</i> to the original action once it is completed, &quot;detach&quot; does <i>not</i> return. Other than that, the two are equivalent.</p> <h3>Try the Delete Feature</h3>
<p>Once you save the Books controller, the server should automatically restart. The &quot;delete&quot; method should now appear in the &quot;Loaded Chained actions&quot; section of the startup debug output:</p>

<pre>    [debug] Loaded Chained actions:
    .-------------------------------------+--------------------------------------.
    | Path Spec                           | Private                              |
    +-------------------------------------+--------------------------------------+
    | /books/id/*/delete                  | /books/base (0)                      |
    |                                     | -&gt; /books/object (1)                 |
    |                                     | =&gt; /books/delete                     |
    | /books/form_create                  | /books/base (0)                      |
    |                                     | =&gt; /books/form_create                |
    | /books/form_create_do               | /books/base (0)                      |
    |                                     | =&gt; /books/form_create_do             |
    | /books/url_create/*/*/*             | /books/base (0)                      |
    |                                     | =&gt; /books/url_create                 |
    '-------------------------------------+--------------------------------------'
</pre>
<p>Then point your browser to &lt;http://localhost:3000/books/list&gt; and click the &quot;Delete&quot; link next to the first &quot;TCPIP_Illustrated_Vol-2&quot;. A green &quot;Book deleted&quot; status message should display at the top of the page, along with a list of the eight remaining books. You will also see the cascading delete operation via the DBIC_TRACE output:</p>

<pre>    SELECT me.id, me.title, me.rating FROM book me WHERE ( ( me.id = ? ) ): '6'
    DELETE FROM book WHERE ( id = ? ): '6'
</pre>
<p>If you get the error &quot;file error - books/delete.tt2: not found&quot; then you probably forgot to uncomment the template line in &quot;sub list&quot; at the end of chapter 3.</p> <h3>Fixing a Dangerous URL</h3>
<p>Note the URL in your browser once you have performed the deletion in the prior step -- it is still referencing the delete action:</p>

<pre>    http://localhost:3000/books/id/6/delete
</pre>
<p>What if the user were to press reload with this URL still active? In this case the redundant delete is harmless (although it does generate an exception screen, it doesn't perform any undesirable actions on the application or database), but in other cases this could clearly lead to trouble.</p>
<p>We can improve the logic by converting to a redirect. Unlike &quot;$c-&gt;forward('list'))&quot; or &quot;$c-&gt;detach('list'))&quot; that perform a server-side alteration in the flow of processing, a redirect is a client-side mechanism that causes the browser to issue an entirely new request. As a result, the URL in the browser is updated to match the destination of the redirection URL.</p>
<p>To convert the forward used in the previous section to a redirect, open <i>lib/MyApp/Controller/Books.pm</i> and edit the existing &quot;sub delete&quot; method to match:</p>

<pre>    =head2 delete
    Delete a book
    =cut
    sub delete :Chained('object') :PathPart('delete') :Args(0) {
        my ($self, $c) = @_;
        # Use the book object saved by 'object' and delete it along
        # with related 'book_author' entries
        $c-&gt;stash-&gt;{object}-&gt;delete;
        # Set a status message to be displayed at the top of the view
        $c-&gt;stash-&gt;{status_msg} = &quot;Book deleted.&quot;;
        # Redirect the user back to the list page.  Note the use
        # of $self-&gt;action_for as earlier in this section (BasicCRUD)
        $c-&gt;response-&gt;redirect($c-&gt;uri_for($self-&gt;action_for('list')));
    }
</pre> <h3>Try the Delete and Redirect Logic</h3>
<p>Point your browser to &lt;http://localhost:3000/books/list&gt; (don't just hit &quot;Refresh&quot; in your browser since we left the URL in an invalid state in the previous section!) and delete the first copy of the remaining two &quot;TCPIP_Illustrated_Vol-2&quot; books. The URL in your browser should return to the &lt;http://localhost:3000/books/list&gt; URL, so that is an improvement, but notice that <i>no green &quot;Book deleted&quot; status message is</i> <i>displayed</i>. Because the stash is reset on every request (and a redirect involves a second request), the &quot;status_msg&quot; is cleared before it can be displayed.</p> <h3>Using 'uri_for' to Pass Query Parameters</h3>
<p>There are several ways to pass information across a redirect. One option is to use the &quot;flash&quot; technique that we will see in Chapter 5 of this tutorial; however, here we will pass the information via query parameters on the redirect itself. Open <i>lib/MyApp/Controller/Books.pm</i> and update the existing &quot;sub delete&quot; method to match the following:</p>

<pre>    =head2 delete
    Delete a book
    =cut
    sub delete :Chained('object') :PathPart('delete') :Args(0) {
        my ($self, $c) = @_;
        # Use the book object saved by 'object' and delete it along
        # with related 'book_author' entries
        $c-&gt;stash-&gt;{object}-&gt;delete;
        # Redirect the user back to the list page with status msg as an arg
        $c-&gt;response-&gt;redirect($c-&gt;uri_for($self-&gt;action_for('list'),
            {status_msg =&gt; &quot;Book deleted.&quot;}));
    }
</pre>
<p>This modification simply leverages the ability of &quot;uri_for&quot; to include an arbitrary number of name/value pairs in a hash reference. Next, we need to update <i>root/src/wrapper.tt2</i> to handle &quot;status_msg&quot; as a query parameter:</p>

<pre>    ...
    &lt;div id=&quot;content&quot;&gt;
        [%# Status and error messages %]
        &lt;span class=&quot;message&quot;&gt;[%
            status_msg || c.request.params.status_msg | html %]&lt;/span&gt;
        &lt;span class=&quot;error&quot;&gt;[% error_msg %]&lt;/span&gt;
        [%# This is where TT will stick all of your template's contents. -%]
        [% content %]
    &lt;/div&gt;&lt;!-- end content --&gt;
    ...
</pre>
<p>Although the sample above only shows the &quot;content&quot; div, leave the rest of the file intact -- the only change we made to the <i>wrapper.tt2</i> was to add &quot;&quot;|| c.request.params.status_msg&quot;&quot; to the &quot;&lt;span class=&quot;message&quot;&gt;&quot; line. Note that we definitely want the &quot;&quot;| html&quot;&quot; TT filter here since it would be easy for users to modify the message on the URL and possibly inject harmful code into the application if we left that off.</p> <h3>Try the Delete and Redirect With Query Param Logic</h3>
<p>Point your browser to &lt;http://localhost:3000/books/list&gt; (you should now be able to safely hit &quot;refresh&quot; in your browser). Then delete the remaining copy of &quot;TCPIP_Illustrated_Vol-2&quot;. The green &quot;Book deleted&quot; status message should return. But notice that you can now hit the &quot;Reload&quot; button in your browser and it just redisplays the book list (and it correctly shows it without the &quot;Book deleted&quot; message on redisplay).</p>
<p><b>NOTE:</b> Be sure to check out Authentication where we use an improved technique that is better suited to your real world applications.</p> <h2>EXPLORING THE POWER OF DBIC</h2>
<p>In this section we will explore some additional capabilities offered by DBIx::Class. Although these features have relatively little to do with Catalyst per se, you will almost certainly want to take advantage of them in your applications.</p> <h3>Add Datetime Columns to Our Existing Books Table</h3>
<p>Let's add two columns to our existing &quot;books&quot; table to track when each book was added and when each book is updated:</p>

<pre>    $ sqlite3 myapp.db
    sqlite&gt; ALTER TABLE book ADD created TIMESTAMP;
    sqlite&gt; ALTER TABLE book ADD updated TIMESTAMP;
    sqlite&gt; UPDATE book SET created = DATETIME('NOW'), updated = DATETIME('NOW');
    sqlite&gt; SELECT * FROM book;
    1|CCSP SNRS Exam Certification Guide|5|2010-02-16 04:15:45|2010-02-16 04:15:45
    2|TCP/IP Illustrated, Volume 1|5|2010-02-16 04:15:45|2010-02-16 04:15:45
    3|Internetworking with TCP/IP Vol.1|4|2010-02-16 04:15:45|2010-02-16 04:15:45
    4|Perl Cookbook|5|2010-02-16 04:15:45|2010-02-16 04:15:45
    5|Designing with Web Standards|5|2010-02-16 04:15:45|2010-02-16 04:15:45
    9|TCP/IP Illustrated, Vol 3|5|2010-02-16 04:15:45|2010-02-16 04:15:45
    sqlite&gt; .quit
    $
</pre>
<p>Here are the commands without the surrounding sqlite3 prompt and output in case you want to cut and paste them as a single block (but still start sqlite3 before you paste these in):</p>

<pre>    ALTER TABLE book ADD created TIMESTAMP;
    ALTER TABLE book ADD updated TIMESTAMP;
    UPDATE book SET created = DATETIME('NOW'), updated = DATETIME('NOW');
    SELECT * FROM book;
</pre>
<p>This will modify the &quot;books&quot; table to include the two new fields and populate those fields with the current time.</p> <h3>Update DBIx::Class to Automatically Handle the Datetime Columns</h3>
<p>Next, we should re-run the DBIC helper to update the Result Classes with the new fields:</p>

<pre>    $ script/myapp_create.pl model DB DBIC::Schema MyApp::Schema \
        create=static components=TimeStamp dbi:SQLite:myapp.db \
        on_connect_do=&quot;PRAGMA foreign_keys = ON&quot;
     exists &quot;/home/catalyst/dev/MyApp/script/../lib/MyApp/Model&quot;
     exists &quot;/home/catalyst/dev/MyApp/script/../t&quot;
    Dumping manual schema for MyApp::Schema to directory /home/catalyst/dev/MyApp/script/../lib ...
    Schema dump completed.
     exists &quot;/home/catalyst/dev/MyApp/script/../lib/MyApp/Model/DB.pm&quot;
</pre>
<p>Notice that we modified our use of the helper slightly: we told it to include the DBIx::Class::TimeStamp in the &quot;load_components&quot; line of the Result Classes.</p>
<p>If you open <i>lib/MyApp/Schema/Result/Book.pm</i> in your editor you should see that the &quot;created&quot; and &quot;updated&quot; fields are now included in the call to add_columns(). However, also notice that the &quot;many_to_many&quot; relationships we manually added below the &quot;&quot;# DO NOT MODIFY...&quot;&quot; line were automatically preserved.</p>
<p>While we <i>lib/MyApp/Schema/Result/Book.pm</i> open, let's update it with some additional information to have DBIC automatically handle the updating of these two fields for us. Insert the following code at the bottom of the file (it <b>must</b> be <b>below</b> the &quot;&quot;# DO NOT MODIFY...&quot;&quot; line and <b>above</b> the &quot;1;&quot; on the last line):</p>

<pre>    #
    # Enable automatic date handling
    #
    __PACKAGE__-&gt;add_columns(
        &quot;created&quot;,
        { data_type =&gt; 'timestamp', set_on_create =&gt; 1 },
        &quot;updated&quot;,
        { data_type =&gt; 'timestamp', set_on_create =&gt; 1, set_on_update =&gt; 1 },
    );
</pre>
<p>This will override the definition for these fields that Schema::Loader placed at the top of the file. The &quot;set_on_create&quot; and &quot;set_on_update&quot; options will cause DBIx::Class to automatically update the timestamps in these columns whenever a row is created or modified.</p>
<p><b>Note</b> that adding the lines above will cause the development server to automatically restart if you are running it with the &quot;-r&quot; option. In other words, the development server is smart enough to restart not only for code under the <i>MyApp/Controller/</i>, <i>MyApp/Model/</i>, and <i>MyApp/View/</i> directories, but also under other directions such as our &quot;external DBIC model&quot; in <i>MyApp/Schema/</i>. However, also note that it's smart enough to <b>not</b> restart when you edit your &quot;.tt2&quot; files under <i>root/</i>.</p>
<p>Then enter the following URL into your web browser:</p>

<pre>    http://localhost:3000/books/url_create/TCPIP_Illustrated_Vol-2/5/4
</pre>
<p>You should get the same &quot;Book Created&quot; screen we saw earlier. However, if you now use the sqlite3 command-line tool to dump the &quot;books&quot; table, you will see that the new book we added has an appropriate date and time entered for it (see the last line in the listing below):</p>

<pre>    $ sqlite3 myapp.db &quot;select * from book&quot;
    1|CCSP SNRS Exam Certification Guide|5|2010-02-16 04:15:45|2010-02-16 04:15:45
    2|TCP/IP Illustrated, Volume 1|5|2010-02-16 04:15:45|2010-02-16 04:15:45
    3|Internetworking with TCP/IP Vol.1|4|2010-02-16 04:15:45|2010-02-16 04:15:45
    4|Perl Cookbook|5|2010-02-16 04:15:45|2010-02-16 04:15:45
    5|Designing with Web Standards|5|2010-02-16 04:15:45|2010-02-16 04:15:45
    9|TCP/IP Illustrated, Vol 3|5|2010-02-16 04:15:45|2010-02-16 04:15:45
    10|TCPIP_Illustrated_Vol-2|5|2010-02-16 04:18:42|2010-02-16 04:18:42
</pre>
<p>Notice in the debug log that the SQL DBIC generated has changed to incorporate the datetime logic:</p>

<pre>    INSERT INTO book ( created, rating, title, updated ) VALUES ( ?, ?, ?, ? ):
    '2010-02-16 04:18:42', '5', 'TCPIP_Illustrated_Vol-2', '2010-02-16 04:18:42'
    INSERT INTO book_author ( author_id, book_id ) VALUES ( ?, ? ): '4', '10'
</pre> <h3>Create a ResultSet Class</h3>
<p>An often overlooked but extremely powerful features of DBIC is that it allows you to supply your own subclasses of DBIx::Class::ResultSet. This can be used to pull complex and unsightly &quot;query code&quot; out of your controllers and encapsulate it in a method of your ResultSet Class. These &quot;canned queries&quot; in your ResultSet Class can then be invoked via a single call, resulting in much cleaner and easier to read controller code (or View code, if that's where you want to call it).</p>
<p>To illustrate the concept with a fairly simple example, let's create a method that returns books added in the last 10 minutes. Start by making a directory where DBIx::Class will look for our ResultSet Class:</p>

<pre>    $ mkdir lib/MyApp/Schema/ResultSet
</pre>
<p>Then open <i>lib/MyApp/Schema/ResultSet/Book.pm</i> and enter the following:</p>

<pre>    package MyApp::Schema::ResultSet::Book;
    use strict;
    use warnings;
    use base 'DBIx::Class::ResultSet';
    =head2 created_after
    A predefined search for recently added books
    =cut
    sub created_after {
        my ($self, $datetime) = @_;
        my $date_str = $self-&gt;result_source-&gt;schema-&gt;storage
                              -&gt;datetime_parser-&gt;format_datetime($datetime);
        return $self-&gt;search({
            created =&gt; { '&gt;' =&gt; $date_str }
        });
    }
    1;
</pre>
<p>Then add the following method to the <i>lib/MyApp/Controller/Books.pm</i>:</p>

<pre>    =head2 list_recent
    List recently created books
    =cut
    sub list_recent :Chained('base') :PathPart('list_recent') :Args(1) {
        my ($self, $c, $mins) = @_;
        # Retrieve all of the book records as book model objects and store in the
        # stash where they can be accessed by the TT template, but only
        # retrieve books created within the last $min number of minutes
        $c-&gt;stash(books =&gt; [$c-&gt;model('DB::Book')
                                -&gt;created_after(DateTime-&gt;now-&gt;subtract(minutes =&gt; $mins))]);
        # Set the TT template to use.  You will almost always want to do this
        # in your action methods (action methods respond to user input in
        # your controllers).
        $c-&gt;stash(template =&gt; 'books/list.tt2');
    }
</pre>
<p>Now try different values for the &quot;minutes&quot; argument (the final number value) using the URL &quot;http://localhost:3000/books/list_recent/_#_&quot; in your browser. For example, this would list all books added in the last fifteen minutes:</p>

<pre>    http://localhost:3000/books/list_recent/15
</pre>
<p>Depending on how recently you added books, you might want to try a higher or lower value for the minutes.</p> <h3>Chaining ResultSets</h3>
<p>One of the most helpful and powerful features in DBIx::Class is that it allows you to &quot;chain together&quot; a series of queries (note that this has nothing to do with the &quot;Chained Dispatch&quot; for Catalyst that we were discussing earlier). Because each ResultSet method returns another ResultSet, you can take an initial query and immediately feed that into a second query (and so on for as many queries you need). Note that no matter how many ResultSets you chain together, the database itself will not be hit until you use a method that attempts to access the data. And, because this technique carries over to the ResultSet Class feature we implemented in the previous section for our &quot;canned search&quot;, we can combine the two capabilities. For example, let's add an action to our &quot;Books&quot; controller that lists books that are both recent <i>and</i> have &quot;TCP&quot; in the title. Open up <i>lib/MyApp/Controller/Books.pm</i> and add the following method:</p>

<pre>    =head2 list_recent_tcp
    List recently created books
    =cut
    sub list_recent_tcp :Chained('base') :PathPart('list_recent_tcp') :Args(1) {
        my ($self, $c, $mins) = @_;
        # Retrieve all of the book records as book model objects and store in the
        # stash where they can be accessed by the TT template, but only
        # retrieve books created within the last $min number of minutes
        # AND that have 'TCP' in the title
        $c-&gt;stash(books =&gt; [
                $c-&gt;model('DB::Book')
                    -&gt;created_after(DateTime-&gt;now-&gt;subtract(minutes =&gt; $mins))
                    -&gt;search({title =&gt; {'like', '%TCP%'}})
            ]);
        # Set the TT template to use.  You will almost always want to do this
        # in your action methods (action methods respond to user input in
        # your controllers).
        $c-&gt;stash(template =&gt; 'books/list.tt2');
    }
</pre>
<p>To try this out, enter the following URL into your browser:</p>

<pre>    http://localhost:3000/books/list_recent_tcp/100
</pre>
<p>And you should get a list of books added in the last 100 minutes that contain the string &quot;TCP&quot; in the title. However, if you look at all books within the last 100 minutes, you should get a longer list (again, you might have to adjust the number of minutes depending on how recently you added books to your database):</p>

<pre>    http://localhost:3000/books/list_recent/100
</pre>
<p>Take a look at the DBIC_TRACE output in the development server log for the first URL and you should see something similar to the following:</p>

<pre>    SELECT me.id, me.title, me.rating, me.created, me.updated FROM book me
    WHERE ( ( title LIKE ? AND created &gt; ? ) ): '%TCP%', '2010-02-16 02:49:32'
</pre>
<p>However, let's not pollute our controller code with this raw &quot;TCP&quot; query -- it would be cleaner to encapsulate that code in a method on our ResultSet Class. To do this, open <i>lib/MyApp/Schema/ResultSet/Book.pm</i> and add the following method:</p>

<pre>    =head2 title_like
    A predefined search for books with a 'LIKE' search in the string
    =cut
    sub title_like {
        my ($self, $title_str) = @_;
        return $self-&gt;search({
            title =&gt; { 'like' =&gt; &quot;%$title_str%&quot; }
        });
    }
</pre>
<p>We defined the search string as $title_str to make the method more flexible. Now update the &quot;list_recent_tcp&quot; method in <i>lib/MyApp/Controller/Books.pm</i> to match the following (we have replaced the &quot;-&gt;search&quot; line with the &quot;-&gt;title_like&quot; line shown here -- the rest of the method should be the same):</p>

<pre>    =head2 list_recent_tcp
    List recently created books
    =cut
    sub list_recent_tcp :Chained('base') :PathPart('list_recent_tcp') :Args(1) {
        my ($self, $c, $mins) = @_;
        # Retrieve all of the book records as book model objects and store in the
        # stash where they can be accessed by the TT template, but only
        # retrieve books created within the last $min number of minutes
        # AND that have 'TCP' in the title
        $c-&gt;stash(books =&gt; [
                $c-&gt;model('DB::Book')
                    -&gt;created_after(DateTime-&gt;now-&gt;subtract(minutes =&gt; $mins))
                    -&gt;title_like('TCP')
            ]);
        # Set the TT template to use.  You will almost always want to do this
        # in your action methods (action methods respond to user input in
        # your controllers).
        $c-&gt;stash(template =&gt; 'books/list.tt2');
    }
</pre>
<p>Try out the &quot;list_recent_tcp&quot; and &quot;list_recent&quot; URLs as we did above. They should work just the same, but our code is obviously cleaner and more modular, while also being more flexible at the same time.</p> <h3>Adding Methods to Result Classes</h3>
<p>In the previous two sections we saw a good example of how we could use DBIx::Class ResultSet Classes to clean up our code for an entire query (for example, our &quot;canned searches&quot; that filtered the entire query). We can do a similar improvement when working with individual rows as well. Whereas the ResultSet construct is used in DBIC to correspond to an entire query, the Result Class construct is used to represent a row. Therefore, we can add row-specific &quot;helper methods&quot; to our Result Classes stored in <i>lib/MyApp/Schema/Result/</i>. For example, open <i>lib/MyApp/Schema/Result/Author.pm</i> and add the following method (as always, it must be above the closing &quot;&quot;1;&quot;&quot;):</p>

<pre>    #
    # Row-level helper methods
    #
    sub full_name {
        my ($self) = @_;
        return $self-&gt;first_name . ' ' . $self-&gt;last_name;
    }
</pre>
<p>This will allow us to conveniently retrieve both the first and last name for an author in one shot. Now open <i>root/src/books/list.tt2</i> and change the definition of &quot;tt_authors&quot; from this:</p>

<pre>    ...
      [% tt_authors = [ ];
         tt_authors.push(author.last_name) FOREACH author = book.authors %]
    ...
</pre>
<p>to:</p>

<pre>    ...
      [% tt_authors = [ ];
         tt_authors.push(author.full_name) FOREACH author = book.authors %]
    ...
</pre>
<p>(Only &quot;author.last_name&quot; was changed to &quot;author.full_name&quot; -- the rest of the file should remain the same.)</p>
<p>Now go to the standard book list URL:</p>

<pre>    http://localhost:3000/books/list
</pre>
<p>The &quot;Author(s)&quot; column will now contain both the first and last name. And, because the concatenation logic was encapsulated inside our Result Class, it keeps the code inside our TT template nice and clean (remember, we want the templates to be as close to pure HTML markup as possible). Obviously, this capability becomes even more useful as you use it to remove even more complicated row-specific logic from your templates!</p> <h3>Moving Complicated View Code to the Model</h3>
<p>The previous section illustrated how we could use a Result Class method to print the full names of the authors without adding any extra code to our view, but it still left us with a fairly ugly mess (see <i>root/src/books/list.tt2</i>):</p>

<pre>    ...
    &lt;td&gt;
        [% # NOTE: See Chapter 4 for a better way to do this!                      -%]
        [% # First initialize a TT variable to hold a list.  Then use a TT FOREACH -%]
        [% # loop in 'side effect notation' to load just the last names of the     -%]
        [% # authors into the list. Note that the 'push' TT vmethod does not print -%]
        [% # a value, so nothing will be printed here.  But, if you have something -%]
        [% # in TT that does return a method and you don't want it printed, you    -%]
        [% # can: 1) assign it to a bogus value, or 2) use the CALL keyword to     -%]
        [% # call it and discard the return value.                                 -%]
        [% tt_authors = [ ];
           tt_authors.push(author.full_name) FOREACH author = book.authors %]
        [% # Now use a TT 'virtual method' to display the author count in parens   -%]
        [% # Note the use of the TT filter &quot;| html&quot; to escape dangerous characters -%]
        ([% tt_authors.size | html %])
        [% # Use another TT vmethod to join &amp; print the names &amp; comma separators   -%]
        [% tt_authors.join(', ') | html %]
    &lt;/td&gt;
    ...
</pre>
<p>Let's combine some of the techniques used earlier in this section to clean this up. First, let's add a method to our Book Result Class to return the number of authors for a book. Open <i>lib/MyApp/Schema/Result/Book.pm</i> and add the following method:</p>

<pre>    =head2 author_count
    Return the number of authors for the current book
    =cut
    sub author_count {
        my ($self) = @_;
        # Use the 'many_to_many' relationship to fetch all of the authors for the current
        # and the 'count' method in DBIx::Class::ResultSet to get a SQL COUNT
        return $self-&gt;authors-&gt;count;
    }
</pre>
<p>Next, let's add a method to return a list of authors for a book to the same <i>lib/MyApp/Schema/Result/Book.pm</i> file:</p>

<pre>    =head2 author_list
    Return a comma-separated list of authors for the current book
    =cut
    sub author_list {
        my ($self) = @_;
        # Loop through all authors for the current book, calling all the 'full_name'
        # Result Class method for each
        my @names;
        foreach my $author ($self-&gt;authors) {
            push(@names, $author-&gt;full_name);
        }
        return join(', ', @names);
    }
</pre>
<p>This method loops through each author, using the &quot;full_name&quot; Result Class method we added to <i>lib/MyApp/Schema/Result/Author.pm</i> in the prior section.</p>
<p>Using these two methods, we can simplify our TT code. Open <i>root/src/books/list.tt2</i> and update the &quot;Author(s)&quot; table cell to match the following:</p>

<pre>    ...
    &lt;td&gt;
        [% # Print count and author list using Result Class methods -%]
        ([% book.author_count | html %]) [% book.author_list | html %]
    &lt;/td&gt;
    ...
</pre>
<p>Although most of the code we removed comprised comments, the overall effect is dramatic... because our view code is so simple, we don't need huge comments to clue people in to the gist of our code. The view code is now self-documenting and readable enough that you could probably get by with no comments at all. All of the &quot;complex&quot; work is being done in our Result Class methods (and, because we have broken the code into nice, modular chunks, the Result Class code is hardly something you would call complex).</p>
<p>As we saw in this section, always strive to keep your view AND controller code as simple as possible by pulling code out into your model objects. Because DBIx::Class can be easily extended in so many ways, it's an excellent to way accomplish this objective. It will make your code cleaner, easier to write, less error-prone, and easier to debug and maintain.</p>
<p>Before you conclude this section, hit Refresh in your browser... the output should be the same even though the backend code has been trimmed down.</p>
<p>You can jump to the next chapter of the tutorial here: Authentication</p> <h2>AUTHOR</h2>
<p>Kennedy Clark, &quot;hkclark@gmail.com&quot;</p>
<p>Feel free to contact the author for any errors or suggestions, but the best way to report issues is via the CPAN RT Bug system at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Manual&gt;.</p>
<p>Copyright 2006-2011, Kennedy Clark, under the Creative Commons Attribution Share-Alike License Version 3.0 (&lt;https://creativecommons.org/licenses/by-sa/3.0/us/&gt;).</p>
