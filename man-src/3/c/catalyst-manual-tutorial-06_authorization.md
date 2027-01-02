---
title: "Catalyst::Manual::Tutorial::06_Authorization(3)"
name: "catalyst-manual-tutorial-06_authorization"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-tutorial-06_authorization/"
description: "Catalyst::Manual::Tutorial::06_Authorization – Catalyst Tutorial - Chapter 6: Authorization"
---

<p>Catalyst::Manual::Tutorial::06_Authorization – Catalyst Tutorial - Chapter 6: Authorization</p> <h2>OVERVIEW</h2>
<p>This is <b>Chapter 6 of 10</b> for the Catalyst tutorial.</p>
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
<dd><b>06_Authorization</b></dd> 
<dt>7.</dt> 
<dd>Debugging</dd> 
<dt>8.</dt> 
<dd>Testing</dd> 
<dt>9.</dt> 
<dd>Advanced CRUD</dd> 
<dt>10.</dt> 
<dd>Appendices</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This chapter of the tutorial adds role-based authorization to the existing authentication implemented in Chapter 5. It provides simple examples of how to use roles in both TT templates and controller actions. The first half looks at basic authorization concepts. The second half looks at how moving your authorization code to your model can simplify your code and make things easier to maintain.</p>
<p>Source code for the tutorial in included in the <i>/home/catalyst/Final</i> directory of the Tutorial Virtual machine (one subdirectory per chapter). There are also instructions for downloading the code in Catalyst::Manual::Tutorial::01_Intro.</p> <h2>BASIC AUTHORIZATION</h2>
<p>In this section you learn the basics of how authorization works under Catalyst.</p> <h3>Update Plugins to Include Support for Authorization</h3>
<p>Edit &quot;lib/MyApp.pm&quot; and add &quot;Authorization::Roles&quot; to the list:</p>

<pre>    # Load plugins
    use Catalyst qw/
        -Debug
        ConfigLoader
        Static::Simple
        StackTrace
        Authentication
        Authorization::Roles
        Session
        Session::Store::File
        Session::State::Cookie
        StatusMessage
    /;
</pre>
<p>Once again, include this additional plugin as a new dependency in the Makefile.PL file like this:</p>

<pre>    requires 'Catalyst::Plugin::Authorization::Roles';
</pre> <h3>Add Role-Specific Logic to the &quot;Book List&quot; Template</h3>
<p>Open &quot;root/src/books/list.tt2&quot; in your editor and add the following lines to the bottom of the file:</p>

<pre>    ...
    &lt;p&gt;Hello [% c.user.username %], you have the following roles:&lt;/p&gt;
    &lt;ul&gt;
      [% # Dump list of roles -%]
      [% FOR role = c.user.roles %]&lt;li&gt;[% role %]&lt;/li&gt;[% END %]
    &lt;/ul&gt;
    &lt;p&gt;
    [% # Add some simple role-specific logic to template %]
    [% # Use $c-&gt;check_user_roles() to check authz -%]
    [% IF c.check_user_roles('user') %]
      [% # Give normal users a link for 'logout' %]
      &lt;a href=&quot;[% c.uri_for('/logout') %]&quot;&gt;User Logout&lt;/a&gt;
    [% END %]
    [% # Can also use $c-&gt;user-&gt;check_roles() to check authz -%]
    [% IF c.check_user_roles('admin') %]
      [% # Give admin users a link for 'create' %]
      &lt;a href=&quot;[% c.uri_for(c.controller.action_for('form_create')) %]&quot;&gt;Admin Create&lt;/a&gt;
    [% END %]
    &lt;/p&gt;
</pre>
<p>This code displays a different combination of links depending on the roles assigned to the user.</p> <h3>Limit Books::add to 'admin' Users</h3>
<p>&quot;IF&quot; statements in TT templates simply control the output that is sent to the user's browser; it provides no real enforcement (if users know or guess the appropriate URLs, they are still perfectly free to hit any action within your application). We need to enhance the controller logic to wrap restricted actions with role-validation logic.</p>
<p>For example, we might want to restrict the &quot;formless create&quot; action to admin-level users by editing &quot;lib/MyApp/Controller/Books.pm&quot; and updating &quot;url_create&quot; to match the following code:</p>

<pre>    =head2 url_create
    Create a book with the supplied title and rating,
    with manual authorization
    =cut
    sub url_create :Chained('base') :PathPart('url_create') :Args(3) {
        # In addition to self &amp; context, get the title, rating &amp; author_id args
        # from the URL.  Note that Catalyst automatically puts extra information
        # after the &quot;/&lt;controller_name&gt;/&lt;action_name/&quot; into @_
        my ($self, $c, $title, $rating, $author_id) = @_;
        # Check the user's roles
        if ($c-&gt;check_user_roles('admin')) {
            # Call create() on the book model object. Pass the table
            # columns/field values we want to set as hash values
            my $book = $c-&gt;model('DB::Book')-&gt;create({
                    title   =&gt; $title,
                    rating  =&gt; $rating
                });
            # Add a record to the join table for this book, mapping to
            # appropriate author
            $book-&gt;add_to_book_authors({author_id =&gt; $author_id});
            # Note: Above is a shortcut for this:
            # $book-&gt;create_related('book_authors', {author_id =&gt; $author_id});
            # Assign the Book object to the stash and set template
            $c-&gt;stash(book     =&gt; $book,
                      template =&gt; 'books/create_done.tt2');
        } else {
            # Provide very simple feedback to the user.
            $c-&gt;response-&gt;body('Unauthorized!');
        }
    }
</pre>
<p>To add authorization, we simply wrap the main code of this method in an &quot;if&quot; statement that calls &quot;check_user_roles&quot;. If the user does not have the appropriate permissions, they receive an &quot;Unauthorized!&quot; message. Note that we intentionally chose to display the message this way to demonstrate that TT templates will not be used if the response body has already been set. In reality you would probably want to use a technique that maintains the visual continuity of your template layout (for example, using Catalyst::Plugin::StatusMessage as shown in the last chapter to redirect to an &quot;unauthorized&quot; page).</p>
<p><b>TIP</b>: If you want to keep your existing &quot;url_create&quot; method, you can create a new copy and comment out the original by making it look like a Pod comment. For example, put something like &quot;=begin&quot; before &quot;sub add : Local {&quot; and &quot;=end&quot; after the closing &quot;}&quot;.</p> <h3>Try Out Authentication And Authorization</h3>
<p>Make sure the development server is running:</p>

<pre>    $ script/myapp_server.pl -r
</pre>
<p>Now trying going to &lt;http://localhost:3000/books/list&gt; and you should be taken to the login page (you might have to &quot;Shift+Reload&quot; or &quot;Ctrl+Reload&quot; your browser and/or click the &quot;User Logout&quot; link on the book list page). Try logging in with both &quot;test01&quot; and &quot;test02&quot; (both use a password of &quot;mypass&quot;) and notice how the roles information updates at the bottom of the &quot;Book List&quot; page. Also try the &quot;User Logout&quot; link on the book list page.</p>
<p>Now the &quot;url_create&quot; URL will work if you are already logged in as user &quot;test01&quot;, but receive an authorization failure if you are logged in as &quot;test02&quot;. Try:</p>

<pre>    http://localhost:3000/books/url_create/test/1/6
</pre>
<p>while logged in as each user. Use one of the &quot;logout&quot; links (or go to &lt;http://localhost:3000/logout&gt; in your browser directly) when you are done.</p> <h2>ENABLE MODEL-BASED AUTHORIZATION</h2>
<p>Hopefully it's fairly obvious that adding detailed permission checking logic to our controllers and view templates isn't a very clean or scalable way to build role-based permissions into out application. As with many other aspects of MVC web development, the goal is to have your controllers and views be an &quot;thin&quot; as possible, with all of the &quot;fancy business logic&quot; built into your model.</p>
<p>For example, let's add a method to our &quot;Books.pm&quot; Result Class to check if a user is allowed to delete a book. Open &quot;lib/MyApp/Schema/Result/Book.pm&quot; and add the following method (be sure to add it below the &quot;&quot;DO NOT MODIFY ...&quot;&quot; line):</p>

<pre>    =head2 delete_allowed_by
    Can the specified user delete the current book?
    =cut
    sub delete_allowed_by {
        my ($self, $user) = @_;
        # Only allow delete if user has 'admin' role
        return $user-&gt;has_role('admin');
    }
</pre>
<p>Here we call a &quot;has_role&quot; method on our user object, so we should add this method to our Result Class. Open &quot;lib/MyApp/Schema/Result/User.pm&quot; and add the following method below the &quot;&quot;DO NOT MODIFY ...&quot;&quot; line:</p>

<pre>    =head2 has_role
    Check if a user has the specified role
    =cut
    use Perl6::Junction qw/any/;
    sub has_role {
        my ($self, $role) = @_;
        # Does this user posses the required role?
        return any(map { $_-&gt;role } $self-&gt;roles) eq $role;
    }
</pre>
<p>Let's also add Perl6::Junction to the requirements listed in Makefile.PL:</p>

<pre>    requires 'Perl6::Junction';
</pre>
<p><b>Note:</b> Feel free to use &quot;grep&quot; in lieu of Perl6::Junction::any if you prefer. Also, please don't let the use of the Perl6::Junction module above lead you to believe that Catalyst is somehow dependent on Perl 6... we are simply using that module for its easy-to-read &lt;http://blogs.perl.org/users/marc_sebastian_jakobs/2009/11/my-favorite-module-of-the-month-perl6junction.html&gt; &quot;any&quot; function.</p>
<p>Now we need to add some enforcement inside our controller. Open &quot;lib/MyApp/Controller/Books.pm&quot; and update the &quot;delete&quot; method to match the following code:</p>

<pre>    =head2 delete
    Delete a book
    =cut
    sub delete :Chained('object') :PathPart('delete') :Args(0) {
        my ($self, $c) = @_;
        # Check permissions
        $c-&gt;detach('/error_noperms')
            unless $c-&gt;stash-&gt;{object}-&gt;delete_allowed_by($c-&gt;user-&gt;get_object);
        # Saved the PK id for status_msg below
        my $id = $c-&gt;stash-&gt;{object}-&gt;id;
        # Use the book object saved by 'object' and delete it along
        # with related 'book_authors' entries
        $c-&gt;stash-&gt;{object}-&gt;delete;
        # Redirect the user back to the list page
        $c-&gt;response-&gt;redirect($c-&gt;uri_for($self-&gt;action_for('list'),
            {mid =&gt; $c-&gt;set_status_msg(&quot;Deleted book $id&quot;)}));
    }
</pre>
<p>Here, we &quot;detach&quot; to an error page if the user is lacking the appropriate permissions. For this to work, we need to make arrangements for the '/error_noperms' action to work. Open &quot;lib/MyApp/Controller/Root.pm&quot; and add this method:</p>

<pre>    =head2 error_noperms
    Permissions error screen
    =cut
    sub error_noperms :Chained('/') :PathPart('error_noperms') :Args(0) {
        my ($self, $c) = @_;
        $c-&gt;stash(template =&gt; 'error_noperms.tt2');
    }
</pre>
<p>And also add the template file by putting the following text into &quot;root/src/error_noperms.tt2&quot;:</p>

<pre>    &lt;span class=&quot;error&quot;&gt;Permission Denied&lt;/span&gt;
</pre>
<p>Log in as &quot;test01&quot; and create several new books using the &quot;url_create&quot; feature:</p>

<pre>    http://localhost:3000/books/url_create/Test/1/4
</pre>
<p>Then, while still logged in as &quot;test01&quot;, click the &quot;Delete&quot; link next to one of these books. The book should be removed and you should see the usual green &quot;Book deleted&quot; message. Next, click the &quot;User Logout&quot; link and log back in as &quot;test02&quot;. Now try deleting one of the books. You should be taken to the red &quot;Permission Denied&quot; message on our error page.</p>
<p>Use one of the 'Logout' links (or go to the &lt;http://localhost:3000/logout&gt; URL directly) when you are done.</p>
<p>You can jump to the next chapter of the tutorial here: Debugging</p> <h2>AUTHOR</h2>
<p>Kennedy Clark, &quot;hkclark@gmail.com&quot;</p>
<p>Feel free to contact the author for any errors or suggestions, but the best way to report issues is via the CPAN RT Bug system at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Manual&gt;.</p>
<p>Copyright 2006-2011, Kennedy Clark, under the Creative Commons Attribution Share-Alike License Version 3.0 (&lt;https://creativecommons.org/licenses/by-sa/3.0/us/&gt;).</p>
