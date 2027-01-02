---
title: "Catalyst::Manual::Tutorial::09_AdvancedCRUD::09_FormFu(3)"
name: "catalyst-manual-tutorial-09_advancedcrud-09_formfu"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-tutorial-09_advancedcrud-09_formfu/"
description: "Catalyst::Manual::Tutorial::09_AdvancedCRUD::09_FormFu – Catalyst Tutorial - Chapter 9: Advanced CRUD - FormFu"
---

<p>Catalyst::Manual::Tutorial::09_AdvancedCRUD::09_FormFu – Catalyst Tutorial - Chapter 9: Advanced CRUD - FormFu</p> <h2>OVERVIEW</h2>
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
<dd><b>09_Advanced CRUD::09_FormFu</b></dd> 
<dt>10.</dt> 
<dd>Appendices</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This portion of the tutorial explores HTML::FormFu and how it can be used to manage forms, perform validation of form input, as well as save and restore data to/from the database.</p>
<p>See Catalyst::Manual::Tutorial::09_AdvancedCRUD for additional form management options other than HTML::FormFu.</p>
<p>Source code for the tutorial in included in the <i>/home/catalyst/Final</i> directory of the Tutorial Virtual machine (one subdirectory per chapter). There are also instructions for downloading the code in Catalyst::Manual::Tutorial::01_Intro.</p> <h2>HTML::FormFu FORM CREATION</h2>
<p>This section looks at how HTML::FormFu can be used to add additional functionality to the manually created form from Chapter 4.</p> <h3>Inherit From Catalyst::Controller::HTML::FormFu</h3>
<p>First, change your <i>lib/MyApp/Controller/Books.pm</i> to inherit from Catalyst::Controller::HTML::FormFu by changing the &quot;extends&quot; line from the default of:</p>

<pre>    BEGIN {extends 'Catalyst::Controller'; }
</pre>
<p>to use the FormFu base controller class:</p>

<pre>    BEGIN {extends 'Catalyst::Controller::HTML::FormFu'; }
</pre>
<p>Don't forget to add:</p>

<pre>    requires 'HTML::FormFu';
    requires 'Catalyst::Controller::HTML::FormFu';
    requires 'HTML::FormFu::Model::DBIC';
</pre>
<p>to your &quot;Makefile.PL&quot;.</p> <h3>Add Action to Display and Save the Form</h3>
<p>Open <i>lib/MyApp/Controller/Books.pm</i> in your editor and add the following method:</p>

<pre>    =head2 formfu_create
    Use HTML::FormFu to create a new book
    =cut
    sub formfu_create :Chained('base') :PathPart('formfu_create') :Args(0) :FormConfig {
        my ($self, $c) = @_;
        # Get the form that the :FormConfig attribute saved in the stash
        my $form = $c-&gt;stash-&gt;{form};
        # Check if the form has been submitted (vs. displaying the initial
        # form) and if the data passed validation.  &quot;submitted_and_valid&quot;
        # is shorthand for &quot;$form-&gt;submitted &amp;&amp; !$form-&gt;has_errors&quot;
        if ($form-&gt;submitted_and_valid) {
            # Create a new book
            my $book = $c-&gt;model('DB::Book')-&gt;new_result({});
            # Save the form data for the book
            $form-&gt;model-&gt;update($book);
            # Set a status message for the user &amp; return to books list
            $c-&gt;response-&gt;redirect($c-&gt;uri_for($self-&gt;action_for('list'),
                {mid =&gt; $c-&gt;set_status_msg(&quot;Book created&quot;)}));
            $c-&gt;detach;
        } else {
            # Get the authors from the DB
            my @author_objs = $c-&gt;model(&quot;DB::Author&quot;)-&gt;all();
            # Create an array of arrayrefs where each arrayref is an author
            my @authors;
            foreach (sort {$a-&gt;last_name cmp $b-&gt;last_name} @author_objs) {
                push(@authors, [$_-&gt;id, $_-&gt;last_name]);
            }
            # Get the select added by the config file
            my $select = $form-&gt;get_element({type =&gt; 'Select'});
            # Add the authors to it
            $select-&gt;options(\@authors);
        }
        # Set the template
        $c-&gt;stash(template =&gt; 'books/formfu_create.tt2');
    }
</pre> <h3>Create a Form Config File</h3>
<p>Although HTML::FormFu supports any configuration file handled by Config::Any, most people tend to use YAML. First create a directory to hold your form configuration files:</p>

<pre>    $ mkdir -p root/forms/books
</pre>
<p>Then create the file <i>root/forms/books/formfu_create.yml</i> and enter the following text:</p>

<pre>    ---
    # indicator is the field that is used to test for form submission
    indicator: submit
    # Start listing the form elements
    elements:
        # The first element will be a text field for the title
        - type: Text
          name: title
          label: Title
          # This is an optional 'mouse over' title pop-up
          attributes:
            title: Enter a book title here
        # Another text field for the numeric rating
        - type: Text
          name: rating
          label: Rating
          attributes:
            title: Enter a rating between 1 and 5 here
        # Add a drop-down list for the author selection.  Note that we will
        # dynamically fill in all the authors from the controller but we
        # could manually set items in the drop-list by adding this YAML code:
        # options:
        #   - [ '1', 'Bastien' ]
        #   - [ '2', 'Nasseh'  ]
        - type: Select
          name: authors
          label: Author
        # The submit button
        - type: Submit
          name: submit
          value: Submit
</pre>
<p><b>NOTE:</b> Copying and pasting YAML from Perl documentation is sometimes tricky. See the &quot;Config::General Config for this tutorial&quot; section of this document for a more foolproof config format.</p> <h3>Update the CSS</h3>
<p>Edit <i>root/static/css/main.css</i> and add the following lines to the bottom of the file:</p>

<pre>    ...
    input {
        display: block;
    }
    select {
        display: block;
    }
    .submit {
        padding-top: .5em;
        display: block;
    }
</pre>
<p>These changes will display form elements vertically.</p> <h3>Create a Template Page To Display The Form</h3>
<p>Open <i>root/src/books/formfu_create.tt2</i> in your editor and enter the following:</p>

<pre>    [% META title = 'Create/Update Book' %]
    [%# Render the HTML::FormFu Form %]
    [% form %]
    &lt;p&gt;&lt;a href=&quot;[% c.uri_for(c.controller.action_for('list'))
        %]&quot;&gt;Return to book list&lt;/a&gt;&lt;/p&gt;
</pre> <h3>Add Links for Create and Update via &quot;HTML::FormFu&quot;</h3>
<p>Open <i>root/src/books/list.tt2</i> in your editor and add the following to the bottom of the existing file:</p>

<pre>    ...
    &lt;p&gt;
      HTML::FormFu:
      &lt;a href=&quot;[% c.uri_for(c.controller.action_for('formfu_create')) %]&quot;&gt;Create&lt;/a&gt;
    &lt;/p&gt;
</pre>
<p>This adds a new link to the bottom of the book list page that we can use to easily launch our HTML::FormFu-based form.</p> <h3>Test The HTML::FormFu Create Form</h3>
<p>Make sure the server is running with the &quot;-r&quot; restart option:</p>

<pre>    $ script/myapp_server.pl -r
</pre>
<p>Login as &quot;test01&quot; (password: mypass). Once at the Book List page, click the new HTML::FormFu &quot;Create&quot; link at the bottom to display the form. Fill in the following values:</p>

<pre>    Title:  Internetworking with TCP/IP Vol. II
    Rating: 4
    Author: Comer
</pre>
<p>Click the &quot;Submit&quot; button, and you will be returned to the Book List page with a &quot;Book created&quot; status message displayed.</p>
<p>Also note that this implementation allows you to create books with any bogus information. Although we have constrained the authors with the drop-down list (note that this isn't bulletproof because we still have not prevented a user from &quot;hacking&quot; the form to specify other values), there are no restrictions on items such as the length of the title (for example, you can create a one-letter title) and the value of the rating (you can use any number you want, and even non-numeric values with SQLite). The next section will address this concern.</p>
<p><b>Note:</b> Depending on the database you are using and how you established the columns in your tables, the database could obviously provide various levels of &quot;type enforcement&quot; on your data. The key point being made in the previous paragraph is that the <i>web application</i> itself is not performing any validation.</p> <h2>HTML::FormFu VALIDATION AND FILTERING</h2>
<p>Although the use of HTML::FormFu in the previous section did provide an automated mechanism to build the form, the real power of this module stems from functionality that can automatically validate and filter the user input. Validation uses constraints to be sure that users input appropriate data (for example, that the email field of a form contains a valid email address). Filtering can also be used to remove extraneous whitespace from fields or to escape meta-characters in user input.</p> <h3>Add Constraints</h3>
<p>Open <i>root/forms/books/formfu_create.yml</i> in your editor and update it to match:</p>

<pre>    ---
    # indicator is the field that is used to test for form submission
    indicator: submit
    # Start listing the form elements
    elements:
        # The first element will be a text field for the title
        - type: Text
          name: title
          label: Title
          # This is an optional 'mouse over' title pop-up
          attributes:
            title: Enter a book title here
          # Add constraints for the field
          constraints:
            # Force the length to be between 5 and 40 chars
            - type: Length
              min: 5
              max: 40
              # Override the default of 'Invalid input'
              message: Length must be between 5 and 40 characters
        # Another text field for the numeric rating
        - type: Text
          name: rating
          label: Rating
          attributes:
            title: Enter a rating between 1 and 5 here
          # Use Filter to clean up the input data
          # Could use 'NonNumeric' below, but since Filters apply *before*
          # constraints, it would conflict with the 'Integer' constraint below.
          # So let's skip this and just use the constraint.
          #filter:
            # Remove everything except digits
            #- NonNumeric
          # Add constraints to the field
          constraints:
            # Make sure it's a number
            - type: Integer
              message: &quot;Required. Digits only, please.&quot;
            # Check the min &amp; max values
            - type: Range
              min: 1
              max: 5
              message: &quot;Must be between 1 and 5.&quot;
        # Add a select list for the author selection.  Note that we will
        # dynamically fill in all the authors from the controller but we
        # could manually set items in the select by adding this YAML code:
        # options:
        #   - [ '1', 'Bastien' ]
        #   - [ '2', 'Nasseh'  ]
        - type: Select
          name: authors
          label: Author
          # Convert the drop-down to a multi-select list
          multiple: 1
          # Display 3 entries (user can scroll to see others)
          size: 3
          # One could argue we don't need to do filters or constraints for
          # a select list, but it's smart to do validation and sanity
          # checks on this data in case a user &quot;hacks&quot; the input
          # Add constraints to the field
          constraints:
            # Make sure it's a number
            - Integer
        # The submit button
        - type: Submit
          name: submit
          value: Submit
    # Global filters and constraints.
    constraints:
        # The user cannot leave any fields blank
        - Required
        # If not all fields are required, move the Required constraint to the
        # fields that are
    filter:
        # Remove whitespace at both ends
        - TrimEdges
        # Escape HTML characters for safety
        - HTMLEscape
</pre>
<p><b>NOTE:</b> Copying and pasting YAML from Perl documentation is sometimes tricky. See the &quot;Config::General Config for this tutorial&quot; section of this document for a more foolproof config format.</p>
<p>The main changes are:</p>
<ul> <li>The &quot;Select&quot; element for &quot;authors&quot; is changed from a single-select drop-down to a multi-select list by adding configuration for the &quot;multiple&quot; and &quot;size&quot; options in <i>formfu_create.yml</i>.</li> <li>Constraints are added to provide validation of the user input. See HTML::FormFu::Constraint for other constraints that are available.</li> <li>A variety of filters are run on every field to remove and escape unwanted input. See HTML::FormFu::Filter for more filter options.</li>
</ul> <h3>Try Out the Updated Form</h3>
<p>Make sure you are still logged in as &quot;test01&quot; and try adding a book with various errors: title less than 5 characters, non-numeric rating, a rating of 0 or 6, etc. Also try selecting one, two, and zero authors. When you click Submit, the HTML::FormFu &quot;constraint&quot; items will validate the logic and insert feedback as appropriate. Try adding blank spaces at the front or the back of the title and note that it will be removed.</p>
<p>Note that you can update your FormFu YAML forms and the development server does not need to reload -- the form definition is read from the YAML file each time a controller action uses it.</p> <h2>CREATE AND UPDATE/EDIT ACTION</h2>
<p>Let's expand the work done above to add an edit action. First, open <i>lib/MyApp/Controller/Books.pm</i> and add the following method to the bottom:</p>

<pre>    =head2 formfu_edit
    Use HTML::FormFu to update an existing book
    =cut
    sub formfu_edit :Chained('object') :PathPart('formfu_edit') :Args(0)
            :FormConfig('books/formfu_create.yml') {
        my ($self, $c) = @_;
        # Get the specified book already saved by the 'object' method
        my $book = $c-&gt;stash-&gt;{object};
        # Make sure we were able to get a book
        unless ($book) {
            # Set an error message for the user &amp; return to books list
            $c-&gt;response-&gt;redirect($c-&gt;uri_for($self-&gt;action_for('list'),
                {mid =&gt; $c-&gt;set_error_msg(&quot;Invalid book -- Cannot edit&quot;)}));
            $c-&gt;detach;
        }
        # Get the form that the :FormConfig attribute saved in the stash
        my $form = $c-&gt;stash-&gt;{form};
        # Check if the form has been submitted (vs. displaying the initial
        # form) and if the data passed validation.  &quot;submitted_and_valid&quot;
        # is shorthand for &quot;$form-&gt;submitted &amp;&amp; !$form-&gt;has_errors&quot;
        if ($form-&gt;submitted_and_valid) {
            # Save the form data for the book
            $form-&gt;model-&gt;update($book);
            # Set a status message for the user
            # Set a status message for the user &amp; return to books list
            $c-&gt;response-&gt;redirect($c-&gt;uri_for($self-&gt;action_for('list'),
                {mid =&gt; $c-&gt;set_status_msg(&quot;Book edited&quot;)}));
            $c-&gt;detach;
        } else {
            # Get the authors from the DB
            my @author_objs = $c-&gt;model(&quot;DB::Author&quot;)-&gt;all();
            # Create an array of arrayrefs where each arrayref is an author
            my @authors;
            foreach (sort {$a-&gt;last_name cmp $b-&gt;last_name} @author_objs) {
                push(@authors, [$_-&gt;id, $_-&gt;last_name]);
            }
            # Get the select added by the config file
            my $select = $form-&gt;get_element({type =&gt; 'Select'});
            # Add the authors to it
            $select-&gt;options(\@authors);
            # Populate the form with existing values from DB
            $form-&gt;model-&gt;default_values($book);
        }
        # Set the template
        $c-&gt;stash(template =&gt; 'books/formfu_create.tt2');
    }
</pre>
<p>Most of this code should look familiar to what we used in the &quot;formfu_create&quot; method (in fact, we should probably centralize some of the common code in separate methods). The main differences are:</p>
<ul> <li>We have to manually specify the name of the FormFu .yml file as an argument to &quot;:FormConfig&quot; because the name can no longer be automatically deduced from the name of our action/method (by default, FormFu would look for a file named <i>books/formfu_edit.yml</i>).</li> <li>We load the book object from the stash (found using the $id passed to the Chained object method)</li> <li>We use $id to look up the existing book from the database.</li> <li>We make sure the book lookup returned a valid book. If not, we set the error message and return to the book list.</li> <li>If the form has been submitted and passes validation, we skip creating a new book and just use &quot;$form-&gt;model-&gt;update&quot; to update the existing book.</li> <li>If the form is being displayed for the first time (or has failed validation and it being redisplayed), we use &quot;$form-&gt;model-&gt;default_values&quot; to populate the form with data from the database.</li>
</ul>
<p>Then, edit <i>root/src/books/list.tt2</i> and add a new link below the existing &quot;Delete&quot; link that allows us to edit/update each existing book. The last &lt;td&gt; cell in the book list table should look like the following:</p>

<pre>    ...
    &lt;td&gt;
      [% # Add a link to delete a book %]
      &lt;a href=&quot;[%
        c.uri_for(c.controller.action_for('delete'), [book.id]) %]&quot;&gt;Delete&lt;/a&gt;
      [% # Add a link to edit a book %]
      &lt;a href=&quot;[%
        c.uri_for(c.controller.action_for('formfu_edit'), [book.id]) %]&quot;&gt;Edit&lt;/a&gt;
    &lt;/td&gt;
    ...
</pre>
<p><b>Note:</b> Only add three lines (the &quot;Add a link to edit a book&quot; comment and the href for &quot;formfu_edit&quot;). Make sure you add it below the existing &quot;delete&quot; link.</p> <h3>Try Out the Edit/Update Feature</h3>
<p>Make sure you are still logged in as &quot;test01&quot; and go to the &lt;http://localhost:3000/books/list&gt; URL in your browser. Click the &quot;Edit&quot; link next to &quot;Internetworking with TCP/IP Vol. II&quot;, change the rating to a 3, the &quot;II&quot; at end of the title to the number &quot;2&quot;, add Stevens as a co-author (control-click), and click Submit. You will then be returned to the book list with a &quot;Book edited&quot; message at the top in green. Experiment with other edits to various books.</p> <h3>More Things to Try</h3>
<p>You are now armed with enough knowledge to be dangerous. You can keep tweaking the example application; some things you might want to do:</p>
<ul> <li>Add an appropriate authorization check to the new Edit function.</li> <li>Cleanup the List page so that the Login link only displays when the user isn't logged in and the Logout link only displays when a user is logged in.</li> <li>Add a more sensible policy for when and how users and admins can do things in the CRUD cycle.</li> <li>Support the CRUD cycle for authors.</li>
</ul>
<p>Or you can proceed to write your own application, which is probably the real reason you worked through this Tutorial in the first place.</p> <h3>Config::General Config for this tutorial</h3>
<p>If you are having difficulty with YAML config above, please save the below into the file <i>formfu_create.conf</i> and delete the <i>formfu_create.yml</i> file. The below is in Config::General format which follows the syntax of Apache config files.</p>

<pre>    constraints   Required
    &lt;elements&gt;
        &lt;constraints&gt;
            min   5
            max   40
            type   Length
            message   Length must be between 5 and 40 characters
        &lt;/constraints&gt;
        filter   TrimEdges
        filter   HTMLEscape
        name   title
        type   Text
        label   Title
        &lt;attributes&gt;
            title   Enter a book title here
        &lt;/attributes&gt;
    &lt;/elements&gt;
    &lt;elements&gt;
        constraints   Integer
        filter   TrimEdges
        filter   NonNumeric
        name   rating
        type   Text
        label   Rating
        &lt;attributes&gt;
            title   Enter a rating between 1 and 5 here
        &lt;/attributes&gt;
    &lt;/elements&gt;
    &lt;elements&gt;
        constraints   Integer
        filter   TrimEdges
        filter   HTMLEscape
        name   authors
        type   Select
        label   Author
        multiple   1
        size   3
    &lt;/elements&gt;
    &lt;elements&gt;
        value   Submit
        name   submit
        type   Submit
    &lt;/elements&gt;
    indicator   submit
</pre> <h2>AUTHOR</h2>
<p>Kennedy Clark, &quot;hkclark@gmail.com&quot;</p>
<p>Feel free to contact the author for any errors or suggestions, but the best way to report issues is via the CPAN RT Bug system at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Manual&gt;.</p>
<p>Copyright 2006-2011, Kennedy Clark, under the Creative Commons Attribution Share-Alike License Version 3.0 (&lt;https://creativecommons.org/licenses/by-sa/3.0/us/&gt;).</p>
