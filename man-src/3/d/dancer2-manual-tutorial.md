---
title: "Dancer2::Manual::Tutorial(3)"
name: "dancer2-manual-tutorial"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-manual-tutorial/"
description: "Dancer2::Manual::Tutorial – A step-by-step guide to get you dancing"
---

<p>Dancer2::Manual::Tutorial – A step-by-step guide to get you dancing</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>Dancer2 Tutorial</h2>
<p>In this tutorial, you're going to end up with a working blog application, constructed from simple examples and demonstrations of techniques used in Dancer2 applications.</p>
<p>If you'd like to see the finished product, you can clone the git repository containing the code used in this tutorial:</p>

<pre>    git clone https://github.com/PerlDancer/DLBlog.git
</pre> <h2>Introduction - the Danceyland Blog</h2>
<p>Danceyland wants to share information about happenings at the park on an ongoing basis, and feel the best medium for doing so is by publishing a blog. Your task is to construct a blog engine to facilitate this using Dancer2 and other Perl modules.</p> <h3>What You'll Learn</h3>
<p>By the end of this tutorial, you'll know how to:</p>
<ul> <li>Scaffold a new Dancer2 app</li> <li>Design and construct routes for an application</li> <li>Work with sessions, templates, and databases</li> <li>Extend your Dancer2 applications with plugins</li> <li>Add authentication to Dancer2 applications</li> <li>Perform a basic app deployment</li>
</ul> <h3>Prerequisites</h3>
<ul> <li>Linux, BSD, or Windows with WSL and a Linux distribution installed <p>(Strawberry Perl on Windows may work, but is not guaranteed)</p> </li> <li>SQLite 3, installed via your operating system's package manager</li>
</ul> <h2>Setting Up Your Environment</h2> <h3>Installing Dancer2</h3>
<pre>    cpan Dancer2
</pre>
<p>or</p>

<pre>    cpanm Dancer2
</pre> <h3>Creating Your First App</h3>
<pre>    dancer2 gen -a DLBlog
</pre>
<p>Output:</p>

<pre>    + DLBlog
    + DLBlog/.dancer
    + DLBlog/config.yml
    + DLBlog/cpanfile
    + DLBlog/Makefile.PL
    + DLBlog/MANIFEST.SKIP
    + DLBlog/t
    + DLBlog/t/002_index_route.t
    + DLBlog/t/001_base.t
    + DLBlog/environments
    + DLBlog/environments/production.yml
    + DLBlog/environments/development.yml
    + DLBlog/bin
    + DLBlog/bin/app.psgi
    + DLBlog/views
    + DLBlog/views/index.tt
    + DLBlog/public
    + DLBlog/public/dispatch.cgi
    + DLBlog/public/404.html
    + DLBlog/public/favicon.ico
    + DLBlog/public/500.html
    + DLBlog/public/dispatch.fcgi
    + DLBlog/lib
    + DLBlog/lib/DLBlog.pm
    + DLBlog/views/layouts
    + DLBlog/views/layouts/main.tt
    + DLBlog/public/images
    + DLBlog/public/images/perldancer.jpg
    + DLBlog/public/images/perldancer-bg.jpg
    + DLBlog/public/javascripts
    + DLBlog/public/javascripts/jquery.js
    + DLBlog/public/css
    + DLBlog/public/css/style.css
    + DLBlog/public/css/error.css
    Your new application is ready! To run it:
        cd DLBlog
        plackup bin/app.psgi
    To access your application, point your browser to http://localhost:5000
    If you need community assistance, the following resources are available:
    - Dancer website: https://perldancer.org
    - Twitter: https://twitter.com/PerlDancer/
    - GitHub: https://github.com/PerlDancer/Dancer2/
    - Mailing list: https://lists.perldancer.org/mailman/listinfo/dancer-users
    - IRC: irc.perl.org#dancer
    Happy Dancing!
</pre>
<p>Make sure to change to your new project directory to begin work:</p>

<pre>    cd DLBlog
</pre> <h3>Understanding Directory Structure</h3>
<p>Your application directory now contains several subdirectories:</p>
<dl> 
<dt>bin</dt> 
<dd>Contains the PSGI file that starts your application. Can be used for other utilities and scripts for your application.</dd> 
<dt>environments</dt> 
<dd>Configuration information. One file per environment (such as &quot;development&quot; and &quot;production&quot;).</dd> 
<dt>lib</dt> 
<dd>Your core application code. This is where you'll put your models, controllers, and other code.</dd> 
<dt>public</dt> 
<dd>Contains static files such as images, CSS, and JavaScript. Also contains instance scripts for CGI and FastCGI.</dd> 
<dt>t</dt> 
<dd>Tests for your application.</dd> 
<dt>views</dt> 
<dd>Contains templates and layouts.</dd>
</dl> <h3>Using Plackup for Development</h3>
<pre>    plackup -r bin/app.psgi
</pre>
<p>This autorestarts your application when changes are made to your code. This is ideal during development, but should not be used in a production setting.</p> <h2>Configuring Our Application</h2>
<p>By default, new Dancer2 applications use Dancer2::Template::Tiny. While this works well for some types of apps, it's not well suited to applications like the Danceyland Blog. Instead, we'll configure this application to use Template::Toolkit, a mainstay of Perl templating.</p>
<p>To enable Template Toolkit, you'll need to edit your <i>config.yml</i>:</p>

<pre>    # template engine
    # tiny: default basic template engine
    # template_toolkit: TT
    #template: &quot;tiny&quot;
    template: &quot;template_toolkit&quot;
    engines:
      template:
        template_toolkit:
          # Note: start_tag and end_tag are regexes
          start_tag: '&lt;%'
          end_tag:   '%&gt;'
</pre>
<p>YAML files, such as your application config, support the same comment characters as Perl. Dancer2::Template::Tiny is disabled by commenting that line in your config file, and the default TT config is used by uncommenting the &quot;template&quot; and &quot;engines&quot; configuration.</p>
<p>This tells Dancer2 to:</p>
<dl> 
<dt>Load the Template Toolkit template engine</dt> 
 
<dt>Specify Template Toolkit as the template engine to use</dt> 
 
<dt>Passes configuration to the TT engine (&quot;start_tag, end_tag&quot;)</dt> 

</dl>
<p>We'll visit this file regularly throughout the tutorial.</p>
<p><i>config.yml</i> is the right place to set configuration common to all environments (dev, production, etc.), such as the template engine to use. Later, we'll see how to use different configuration parameters in different environments.</p> <h2>CRUD Routes</h2>
<p>CRUD is an acronym for Create, Read, Update, and Delete. These are the basic operations for any database-driven application, such as the Danceyland Blog.</p> <h3>What Routes are Needed?</h3>
<p>Blogs contain one or more entries, which we need to be able to Create, Read, Update, and Delete. We'll need the following routes:</p>
<ul> <li>Create a blog entry. This corresponds to the HTTP &quot;POST&quot; method. It also requires a form to input the data, which is displayed using the HTTP &quot;GET&quot; method.</li> <li>Read (i.e., display) a blog entry. This corresponds to the HTTP &quot;GET&quot; method.</li> <li>Update a blog entry. If we were building an API or single-page application, this would correspond to the HTTP &quot;PUT&quot; or &quot;PATCH&quot; methods. In a traditional CRUD-based web application, this will use the &quot;POST&quot; method. <p>There is a UI component to this as well, which will use the HTTP &quot;GET&quot; method.</p> </li> <li>Delete a blog entry. If we were building an API or single-page application, this would correspond to the HTTP &quot;DELETE&quot; method. However, for simplicity, we'll use the HTTP &quot;GET&quot; method to prompt the user for confirmation, and a &quot;POST&quot; route to actually perform the deletion.</li>
</ul>
<p>We'll also need a route to see the list of all blog entries. This will use the HTTP &quot;GET&quot; method.</p>
<p><i>Add an Entry (Create)</i></p>
<p>This requires two routes: one to display the create form, and another to process the input and create the entry.</p>
<p>To display the entry form:</p>

<pre>    get '/create' =&gt; sub {
        return &quot;Show the entry form&quot;;
    };
</pre>
<p>To process the input and create the blog entry:</p>

<pre>    post '/create' =&gt; sub {
        return &quot;Creates the new blog entry&quot;;
    };
</pre>
<p><i>Display an Entry (Read)</i></p>
<p>This route is similar to the one needed to display the creation form:</p>

<pre>    get '/entry/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        return &quot;Showing entry ID $id&quot;;
    };
</pre>
<p>The route declaration contains a parameter this time: the id of the blog entry we wish to view. The &quot;route_parameters&quot; keyword is used to fetch the ID passed to our application.</p>
<p><i>Update an Entry (Update)</i></p>
<p>As with adding an entry, this requires two routes: one to display the entry form, and another to process the changes:</p>

<pre>    get '/update/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        return &quot;Show the update form for entry id $id&quot;;
    };
    post '/update/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        return &quot;Updates the specified blog entry&quot;;
    };
</pre>
<p>Again, the entry ID is provided to our Dancer2 application as a route parameter.</p>
<p><i>Delete an Entry (Delete)</i></p>
<p>This also needs two routes: one to confirm the user wants to delete the blog entry, and another to actually delete it:</p>

<pre>    get '/delete/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        return &quot;Show the delete confirmation for entry id $id&quot;;
    };
    post '/delete/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        return &quot;Deletes the specified blog entry&quot;;
    };
</pre>
<p><i>Displaying the Entry List</i></p>
<p>Finally, we need a route to display the list of all blog entries:</p>

<pre>    get '/' =&gt; sub {
        return &quot;Show the list of blog entries&quot;;
    };
</pre> <h3>Putting it all Together</h3>
<p>So far, <i>lib/DLBlog.pm</i> should look like this:</p>

<pre>    package DLBlog;
    use Dancer2;
    get '/' =&gt; sub {
        return &quot;Show the list of blog entries&quot;;
    };
    get '/entry/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        return &quot;Showing entry ID $id&quot;;
    };
    get '/create' =&gt; sub {
        return &quot;Show the entry form&quot;;
    };
    post '/create' =&gt; sub {
        return &quot;Creates the new blog entry&quot;;
    };
    get '/update/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        return &quot;Show the update form for entry id $id&quot;;
    };
    post '/update/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        return &quot;Updates the specified blog entry&quot;;
    };
    get '/delete/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        return &quot;Show the delete confirmation for entry id $id&quot;;
    };
    post '/delete/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        return &quot;Deletes the specified blog entry&quot;;
    };
    true;
</pre>
<p><i>Run your application!</i></p>
<p>Let's see how it works. From the shell:</p>

<pre>    plackup -r bin/app.psgi
</pre>
<p>Then open your browser and test your GET routes (we have nothing to post yet!):</p>
<ul> <li>&lt;http://localhost:5000/&gt;</li> <li>&lt;http://localhost:5000/entry/1&gt;</li> <li>&lt;http://localhost:5000/create&gt;</li> <li>&lt;http://localhost:5000/update/1&gt;</li> <li>&lt;http://localhost:5000/delete/1&gt;</li>
</ul> <h2>Setting Up Views</h2> <h3>Layout</h3>
<p>Let's replace <i>views/layouts/main.tt</i> with simple HTML5 boilerplate:</p>

<pre>    &lt;!DOCTYPE html&gt;
    &lt;html lang=&quot;en&quot;&gt;
      &lt;head&gt;
        &lt;meta charset=&quot;&lt;% settings.charset %&gt;&quot;&gt;
        &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0, user-scalable=yes&quot;&gt;
        &lt;title&gt;&lt;% title %&gt;&lt;/title&gt;
        &lt;link rel=&quot;stylesheet&quot; href=&quot;&lt;% request.uri_base %&gt;/css/style.css&quot;&gt;
      &lt;/head&gt;
      &lt;body&gt;
        &lt;% content %&gt;
        &lt;div id=&quot;footer&quot;&gt;
        Powered by &lt;a href=&quot;https://perldancer.org/&quot;&gt;Dancer2&lt;/a&gt; &lt;% dancer_version %&gt;
        &lt;/div&gt;
      &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>This gives us a barebones framework to build our blog into. It sets proper encoding of characters, an application title, adds a stylesheet, and adds a footer containing the version of Dancer2 powering the blog.</p> <h3>Templates</h3>
<p>The special &quot;&lt;% content %&gt;&quot; variable above is where templates used by our routes will display. Instead of returning a string from the routes defined above, let's create some templates that will contain the UI necessary to interact with the blog, along with some business logic to display them at the right time.</p>
<p><i>The Index Route (</i><i>&quot;/&quot;</i><i>)</i></p>
<p>Replace the existing <i>views/index.tt</i> with the following:</p>

<pre>    &lt;div id=&quot;entries&quot;&gt;
    &lt;% IF entries.size %&gt;
        &lt;dl&gt;
        &lt;% FOREACH entry IN entries %&gt;
            &lt;dt&gt;&lt;a href=&quot;/entry/&lt;% entry.id %&gt;&quot;&gt;&lt;% entry.title | html_entity %&gt;&lt;/a&gt;
                (created at &lt;% entry.created_at | html_entity %&gt;)&lt;/dt&gt;
            &lt;dd&gt;&lt;% entry.summary | html_entity %&gt;&lt;/dd&gt;
        &lt;% END %&gt;
        &lt;/dl&gt;
    &lt;% ELSE %&gt;
        &lt;p&gt;No entries found.&lt;/p&gt;
    &lt;% END %&gt;
    &lt;/div&gt;
</pre>
<p>This list will be populated when we read entries from the database later in this tutorial.</p>
<p>What's with all these &quot;html_entity&quot; things? The &quot;|&quot; is Template Toolkit syntax for a filter, and &quot;html_entity&quot; represents the filter we are using. This particular filter properly excapes characters like ampersands when displaying them as HTML.</p>
<p>To use this template in our app, we'll use the &quot;template&quot; keyword to plug this into our route:</p>

<pre>    get '/' =&gt; sub {
        my @entries; # We'll populate this later
        template 'index', { entries =&gt; \@entries };
    };
</pre>
<p><i>The View Entry Route </i><i>&quot;/entry/:id&quot;</i></p>
<p>We'll create a new template, <i>views/entry.tt</i>, that contains everything we think we'll need to show a blog entry:</p>

<pre>    &lt;% IF entry %&gt;
    &lt;div id=&quot;sidebar&quot;&gt;
        &lt;h1&gt;Posted at&lt;/h1&gt;
        &lt;p&gt;&lt;% entry.created_at | html_entity %&gt;&lt;/p&gt;
        &lt;h1&gt;Summary&lt;/h1&gt;
        &lt;p&gt;&lt;% entry.summary | html_entity %&gt;&lt;/p&gt;
    &lt;/div&gt;
    &lt;div id=&quot;content&quot;&gt;
        &lt;h2&gt;&lt;% entry.title | html_entity %&gt;&lt;/h2&gt;
        &lt;p&gt;&lt;% entry.content | html_entity %&gt;&lt;/p&gt;
    &lt;% ELSE %&gt;
        &lt;p&gt;Invalid entry.&lt;/p&gt;
    &lt;% END %&gt;
    &lt;/div&gt;
</pre>
<p>&quot;entry&quot; is a hashref that has the contents of our blog post. If a valid entry ID isn't provided, we give the user a message explaining so. Otherwise, we'll provide a two column layout with metadata in the sidebar, and blog content on the main part of the page.</p>
<p>This is going to be ugly as written; we'll add some styling at the end to make things look nicer.</p>
<p>Let's modify our route for viewing entries to use this template:</p>

<pre>    get '/entry/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        my $entry; # Populated from the database later
        template 'entry', { entry =&gt; $entry };
    };
</pre>
<p><i>The Create Entry Routes </i><i>&quot;/create&quot;</i></p>
<p>This is just a simple form to create a new blog entry. Create <i>views/create.tt</i> with the following:</p>

<pre>    &lt;div id=&quot;create&quot;&gt;
        &lt;form method=&quot;post&quot; action=&quot;&lt;% request.uri_for('/create') %&gt;&quot;&gt;
            &lt;label for=&quot;title&quot;&gt;Title&lt;/label&gt;
            &lt;input type=&quot;text&quot; name=&quot;title&quot; id=&quot;title&quot;&gt;&lt;br&gt;
            &lt;label for=&quot;summary&quot;&gt;Summary&lt;/label&gt;
            &lt;input type=&quot;text&quot; name=&quot;summary&quot; id=&quot;summary&quot;&gt;&lt;br&gt;
            &lt;label for=&quot;content&quot;&gt;Content&lt;/label&gt;
            &lt;textarea name=&quot;content&quot; id=&quot;content&quot; cols=&quot;50&quot; rows=&quot;10&quot;&gt;&lt;/textarea&gt;&lt;br&gt;
            &lt;input type=&quot;submit&quot;&gt;
        &lt;/form&gt;
    &lt;/div&gt;
</pre>
<p>Using &quot;uri_for&quot; when specifying the POST URL allows Dancer2 to create a proper URL no matter where your app is running from.</p>
<p>This can be added to the create route:</p>

<pre>    get '/create' =&gt; sub {
        template 'create';
    };
</pre>
<p>There is no template when POSTing to &quot;/create&quot;. There are two possible outcomes when creating a blog entry:</p>
<dl> 
<dt>Creation was successful, so we redirect somewhere sensible</dt> 
 
<dt>Creation failed, so we redisplay the filled in form and show an error</dt> 

</dl>
<p>We'll show how to do both of these in the implementation section later. For now:</p>

<pre>    post '/create' =&gt; sub {
        my $new_id = 1;
        redirect uri_for &quot;/entry/$new_id&quot;; # redirect does not need a return
    };
</pre>
<p><i>The Update Entry Routes (</i><i>&quot;/update/:id&quot;</i><i>)</i></p>
<p>Showing the UI for updating a blog entry is similar to what we did in create above, except that we will need to display the existing values of an entry in the form (we don't want to make the user re-enter everything when updating, do we?). Since we have no values to show right now, we will implement this latter part in the implementation section below.</p>
<p>For now, let's just return the existing create form:</p>

<pre>    get '/update/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        template 'create';
    };
</pre>
<p>We don't need a special template for displaying the results of an update, we just need to show the resulting entry. Don't we already have a route that does that though? Why should we do that work again here? We shouldn't!</p>
<p>Dancer2 will let you change the flow of your application using the &quot;forward&quot; or &quot;redirect&quot; keywords. But which should we choose?</p>
<dl> 
<dt>&quot;forward&quot; is an internal redirect</dt> 
<dd>This lets you perform the functionality contained in another route, but it's done internally, which means that the URL shown to the user in their browser's address bar looks like the one they requested. In the case of our update, the browser bar will show &quot;http://localhost:5000/update/1&quot;, but what they would be seeing is the output from &quot;http://localhost:5000/entry/1&quot;. This is not desirable, as it is confusing for a user to look at.</dd> 
<dt>&quot;redirect&quot; is an external redirect</dt> 
<dd>External redirects sends the user to a different URL by sending a redirect response from Dancer2. Even though the user is executing a POST to &quot;http://localhost:5000/update/1&quot;, upon completion, they're browser bar will show &quot;http://localhost:5000/entry/1&quot;. This is a better option, as when an update completes successfully, the URL will match what the user sees in their browser. <p>To do this, let's use the redirect keyword:</p>  <pre>    post '/update/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        redirect uri_for &quot;/entry/$id&quot;; # redirect does not need a return
    };
    </pre> <p>We will show how to update an existing entry later in the tutorial.</p> </dd>
</dl>
<p><i>The Delete Routes</i></p>
<p>It's wouldn't be kind to the user to simply delete an entry without giving them the option to change their mind, and that's what the GET route for deletion is intended to do.</p>
<p>Let's give the user a simple confirmation form. Create <i>views/delete.tt</i>:</p>

<pre>    &lt;div id=&quot;delete&quot;&gt;
        &lt;form method=&quot;post&quot; action=&quot;&lt;% request.uri_for('/delete/' _ id) %&gt;&quot;&gt;
            &lt;p&gt;Delete entry &lt;% id %&gt;. Are you sure?&lt;/p&gt;
            &lt;p&gt;
                &lt;input type=&quot;radio&quot; id=&quot;yes&quot; name=&quot;delete_it&quot; value=&quot;yes&quot;&gt;
                &lt;label for=&quot;yes&quot;&gt;Yes&lt;/label&gt;
            &lt;/p&gt;
            &lt;p&gt;
                &lt;input type=&quot;radio&quot; id=&quot;no&quot; name=&quot;delete_it&quot; value=&quot;no&quot;&gt;
                &lt;label for=&quot;no&quot;&gt;No&lt;/label&gt;
            &lt;/p&gt;
            &lt;input type=&quot;submit&quot;&gt;
        &lt;/form&gt;
    &lt;/div&gt;
</pre>
<p>Our GET route for delete will need to change:</p>

<pre>    get '/delete/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        template 'delete', { id =&gt; $id };
    };
</pre>
<p>Similar to create and update, there's no need to create another template to show the results of a delete. We'll just send the user back to the list of blog entries:</p>

<pre>    post '/delete/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        # Always default to not destroying data
        my $delete_it = body_parameters-&gt;get('delete_it') // 0;
        if( $delete_it ) {
            # Do the deletion here
            redirect uri_for &quot;/&quot;;
        } else {
            # Display our entry again
            redirect uri_for &quot;/entry/$id&quot;;
        }
    };
</pre>
<p>Notice the addition of the &quot;body_parameters&quot;? This is to get the value of the radio button the user selected. This is important to decide if the user actually wants to delete or not.</p> <h3>Reviewing our Application Code</h3>
<p><i>lib/DLBlog.pm</i> should now look like this:</p>

<pre>    package DLBlog;
    use Dancer2;
    get '/' =&gt; sub {
        my @entries; # We'll populate this later
        template 'index', { entries =&gt; \@entries };
    };
    get '/entry/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        my $entry; # Populated from the database later
        template 'entry', { entry =&gt; $entry };
    };
    get '/create' =&gt; sub {
        template 'create';
    };
    post '/create' =&gt; sub {
        my $new_id = 1;
        redirect uri_for &quot;/entry/$new_id&quot;; # redirect does not need a return
    };
    get '/update/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        template 'create';
    };
    post '/update/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        redirect uri_for &quot;/entry/$id&quot;;
    };
    get '/delete/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        template 'delete', { id =&gt; $id };
    };
    post '/delete/:id' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        # Always default to not destroying data
        my $delete_it = body_parameters-&gt;get('delete_it') // 0;
        if( $delete_it ) {
            # Do the deletion here
            redirect uri_for &quot;/&quot;;
        } else {
            # Display our entry again
            redirect uri_for &quot;/entry/$id&quot;;
        }
    };
    true;
</pre> <h3>Adding Utility to our Views</h3>
<p>This is all well and good, but it's not the most functional for our users. A basic menu of available options would help users to understand what actions can be performed in the Danceyland Blog.</p>
<p><i>Adding a Menu to our Layout</i></p>
<p>Let's edit our layout so users can see the same list of options across all pages. By adding the menu once to the layout, we don't have to reproduce this in the list, create, update, and delete templates.</p>
<p>Our menu will look like this:</p>

<pre>    &lt;div id=&quot;menu&quot;&gt;
        &lt;a href=&quot;&lt;% request.uri_for('/') %&gt;&quot;&gt;List All Entries&lt;/a&gt;&amp;nbsp;|&amp;nbsp;
        &lt;a href=&quot;&lt;% request.uri_for('/create') %&gt;&quot;&gt;Create New Entry&lt;/a&gt;
    &lt;/div&gt;
</pre>
<p>Now, let's add it to the top of our layout. The end result looks like:</p>

<pre>    &lt;!DOCTYPE html&gt;
    &lt;html lang=&quot;en&quot;&gt;
      &lt;head&gt;
        &lt;meta charset=&quot;&lt;% settings.charset %&gt;&quot;&gt;
        &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0, user-scalable=yes&quot;&gt;
        &lt;title&gt;&lt;% title %&gt;&lt;/title&gt;
        &lt;link rel=&quot;stylesheet&quot; href=&quot;&lt;% request.uri_base %&gt;/css/style.css&quot;&gt;
      &lt;/head&gt;
      &lt;body&gt;
        &lt;div id=&quot;menu&quot;&gt;
            &lt;a href=&quot;&lt;% request.uri_for('/') %&gt;&quot;&gt;List All Entries&lt;/a&gt;&amp;nbsp;|&amp;nbsp;
            &lt;a href=&quot;&lt;% request.uri_for('/create') %&gt;&quot;&gt;Create New Entry&lt;/a&gt;
        &lt;/div&gt;
        &lt;% content %&gt;
        &lt;div id=&quot;footer&quot;&gt;
        Powered by &lt;a href=&quot;https://perldancer.org/&quot;&gt;Dancer2&lt;/a&gt; &lt;% dancer_version %&gt;
        &lt;/div&gt;
      &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>Refresh your browser to see the menu appear at the top of your page.</p> <h2>The Danceyland Database</h2>
<p>We need some way to persist the blog entries, and relational databases excel at this. We'll use SQLite for this tutorial, but you can use any database supported by Dancer2::Plugin::Database and DBI.</p>
<p>SQLite &lt;https://sqlite.org&gt; is a lightweight, single file database that makes it easy to add relational database functionality to a low-concurrency web application.</p> <h3>Setting Up the Database</h3>
<p>At minimum, we need to create a table to contain our blog entries. Create a new directory for your database and SQL files:</p>

<pre>    $ mkdir db
</pre>
<p>Then create a new file, <i>db/entries.sql</i>, with the following:</p>

<pre>    CREATE TABLE entries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        summary TEXT NOT NULL,
        content TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
</pre>
<p>Later, we'll add an additional table for users.</p>
<p>Let's create our blog database with the above table. From our project directory:</p>

<pre>    $ sqlite3 db/dlblog.db &lt; db/entries.sql
</pre> <h3>Using Dancer2::Plugin::DBIx::Class</h3>
<p>Dancer2::Plugin::DBIx::Class is a plugin that integrates the DBIx::Class Object Relational Mapper (ORM) and Dancer2. It maps tables, rows, and columns into classes, objects, and methods in Perl. DBIx::Class (DBIC for short) makes it convenient to work with databases in your Perl applications and reduces a lot of manual SQL creation.</p>
<p>DBIC is also a large and complex beast, and can take some time to become proficient with it. This tutorial merely scrapes the surface of what you can do with it; for more information, check out DBIx::Class::Manual::DocMap.</p>
<p>You'll also need to install two other dependencies, DBD::SQLite (the SQLite database driver), DBIx::Class::Schema::Loader (for automatically generating database classes from tables), and DateTime::Format::SQLite (to interact with dates in DBIC objects).</p>
<p>Install them using &quot;cpan&quot; or &quot;cpanm&quot;:</p>

<pre>    cpanm DBD::SQLite Dancer2::Plugin::DBIx::Class \
        DBIx::Class::Schema::Loader DateTime::Format::SQLite
</pre>
<p>Add these to your <i>cpanfile</i>:</p>

<pre>    requires &quot;DBD::SQLite&quot;;
    requires &quot;Dancer2::Plugin::DBIx::Class&quot;;
    requires &quot;DBIx::Class::Schema::Loader&quot;;
    requires &quot;DateTime::Format::SQLite&quot;;
</pre>
<p>And then add it to the top of <i>lib/DLBlog.pm</i> after &quot;use Dancer2;&quot;:</p>

<pre>    use Dancer2::Plugin::DBIx::Class;
</pre>
<p>We need to add configuration to tell our plugin where to find the SQLite database. For this project, it's sufficient to put configuration for the database in <i>config.yml</i>. In a production application, you'd have different database credentials in your development and staging environments than you would in your production environment (we'd hope you would anyhow!). And this is where environment config files are handy.</p>
<p>By default, Dancer2 runs your application in the development environment. To that end, we'll add plugin configuration appropriately. Add the following to your <i>environments/development.yml</i> file:</p>

<pre>    plugins:
      DBIx::Class:
        default:
          dsn: &quot;dbi:SQLite:dbname=db/dlblog.db&quot;
          schema_class: &quot;DLBlog::Schema&quot;
          dbi_params:
            RaiseError: 1
            AutoCommit: 1
</pre>
<p>Note that we only provided &quot;DBIx::Class&quot; for the plugin name; Dancer2 automatically infers the &quot;Dancer2::Plugin::&quot; prefix.</p>
<p>As SQLite databases are a local file, we don't need to provide login credentials for the database. The two settings in the &quot;dbi_params&quot; section tell DBIx::Class to raise an error automatically to our code (should one occur), and to automatically manage transactions for us (so we don't have to).</p> <h2>Generating Schema Classes</h2>
<p>DBIx::Class relies on class definitions to map database tables to Perl constructs. Thankfully, DBIx::Class::Schema::Loader can do much of this work for us.</p>
<p>To generate the schema object, and a class that represents the &quot;entries&quot; table, run the following from your shell:</p>

<pre>    dbicdump -o dump_directory=./lib \
        -o components='[&quot;InflateColumn::DateTime&quot;]' \
        DLBlog::Schema dbi:SQLite:db/dlblog.db '{ quote_char =&gt; &quot;\&quot;&quot; }'
</pre>
<p>This creates two new files in your application:</p>
<ul> <li><i>lib/DLBlog/Schema.pm</i> <p>This is a class that represents all database schema.</p> </li> <li><i>lib/DLBlog/Schema/Result/Entry.pm</i> <p>This is a class representing a single row in the &quot;entries&quot; table.</p> </li>
</ul> <h2>Implementing the Danceyland Blog</h2>
<p>Let's start by creating an entry and saving it to the database; all other routes rely on us having at least one entry (in some form).</p> <h3>Performing Queries</h3>
<p>Dancer2::Plugin::DBIx::Class lets us easily perform SQL queries against a database. It does this by providing methods to interact with data, such as &quot;find&quot;, &quot;search&quot;, &quot;create&quot;, and &quot;update&quot;. These methods make for simpler maintenance of code, as they do all the work of writing and executing SQL in the background.</p>
<p>For example, let's use a convenience method to create a new blog entry. Here's the form we created for entering a blog post:</p>

<pre>    &lt;div id=&quot;create&quot;&gt;
        &lt;form method=&quot;post&quot; action=&quot;&lt;% request.uri_for('/create') %&gt;&quot;&gt;
            &lt;label for=&quot;title&quot;&gt;Title&lt;/label&gt;
            &lt;input type=&quot;text&quot; name=&quot;title&quot; id=&quot;title&quot;&gt;&lt;br&gt;
            &lt;label for=&quot;summary&quot;&gt;Summary&lt;/label&gt;
            &lt;input type=&quot;text&quot; name=&quot;summary&quot; id=&quot;summary&quot;&gt;&lt;br&gt;
            &lt;label for=&quot;content&quot;&gt;Content&lt;/label&gt;
            &lt;textarea name=&quot;content&quot; id=&quot;content&quot; cols=&quot;50&quot; rows=&quot;10&quot;&gt;&lt;/textarea&gt;&lt;br&gt;
            &lt;button type=&quot;submit&quot;&gt;Save Entry&lt;/button&gt;
        &lt;/form&gt;
    &lt;/div&gt;
</pre>
<p>We can take values submitted via this form and turn them into a row in the database:</p>

<pre>    post '/create' =&gt; sub {
        my $params = body_parameters();
        my $entry = do {
            try {
                resultset('Entry')-&gt;create( $params-&gt;as_hashref );
            }
            catch( $e ) {
                error &quot;Database error: $e&quot;;
                var error_message =&gt; 'A database error occurred; your entry could not be created',
                forward '/create', {}, { method =&gt; 'GET' };
            }
        };
        redirect uri_for &quot;/entry/&quot; . $entry-&gt;id; # redirect does not need a return
    };
</pre>
<p>Form fields are sent to Dancer2 as body parameters, so we need to use the &quot;body_parameters&quot; keyword to get them:</p>

<pre>    my $params = body_parameters();
</pre>
<p>This returns all body parameters as a single hashref, where each form field name is a key, and the value is what the user input into the form.</p>
<p>In a production environment, you'd want to sanitize this data before attempting a database operation. When you sanitize data, you are ensuring that data contains only the values you would expect to receive. If it's not what you'd expect, you can remove the extra cruft (sanitize), or ask the user to correct their entry.</p>
<p>Database operations can fail, so we should make an attempt to trap any errors. &quot;try/catch&quot; lends itself well to this type of error checking. Newer versions of Perl have a built-in &quot;try&quot; keyword, but older versions do not. To protect against this, let's install Feature::Compat::Try, which uses the built-in &quot;try&quot; if your Perl has it, otherwise provides a backported implementation. To install this module, run <i>cpanm</i>:</p>

<pre>    cpanm Feature::Compat::Try
</pre>
<p>And add it to your <i>cpanfile</i>:</p>

<pre>    requires &quot;Feature::Compat::Try&quot;;
</pre>
<p>Then make sure to include it at the top of your application:</p>

<pre>    use Feature::Compat::Try;
</pre>
<p>The code inside the &quot;try&quot; block will be executed, and if it fails, will &quot;catch&quot; the error, and execute the code in that block.</p>

<pre>    try {
        resultset('Entry')-&gt;create( $params-&gt;as_hashref );
    }
</pre>
<p>This uses the &quot;quick_insert&quot; method of our Database plugin, and passes the values from the form through to create a row in the &quot;entries&quot; table.</p>
<p>If a database error occurs, we need to handle it:</p>

<pre>    catch( $e ) {
        error &quot;Database error: $e&quot;;
        var error_message =&gt; 'A database error occurred; your entry could not be created',
        forward '/create', {}, { method =&gt; 'GET' };
    }
</pre>
<p>The first line creates an error log message containing the actual database error; this will be valuable in helping to debug your application, or troubleshoot a user issue. We then stash a message in a variable to be displayed on the create page once it is redisplayed. For the sake of brevity, we populate message with a really basic error message. In a production application, you'd want to provide the user with a more descriptive message to help them resolve their own problem, if possible.</p>
<p>Why not pass the database error directly to the user? Because this gives a potential attacker information about your database and application.</p>
<p>Finally, we send the user back to the entry form:</p>

<pre>    forward uri_for '/create', {}, { method =&gt; 'GET' };
</pre>
<p>By default, &quot;forward&quot; invokes a route with the same HTTP verb of the route it is executing from. You can change the verb used by passing a third hashref containing the &quot;method&quot; key. The second (empty) hashref contains an optional list of parameters to be passed to the forwarded route.</p>
<p>If the insert succeeds, &quot;create&quot; returns an object that represents the newly created database row, and assigns it to the variable $entry. We can perform additional database operations against this row by calling methods on $entry. As a convenience to the user, we should take them to a page where they can view their new entry:</p>

<pre>    debug 'Created entry ' . $entry-&gt;id . ' for &quot;' . $entry-&gt;title . '&quot;';
    redirect uri_for &quot;/entry/&quot; . $entry-&gt;id; # redirect does not need a return
</pre>
<p>The first line logs a message showing the post was successfully created, then redirects the user to the entry display page on the last line.</p>
<p><i>Redisplaying the Create Form</i></p>
<p>In the case of an error, it's a good practice to redisplay the original form with the previous values populated. We could add code in our POST route to redisplay the form, or we could use the code we already wrote to display the form instead. We'll go with the latter.</p>
<p>Dancer2's &quot;var&quot; keyword lets you create variables to use elsewhere in your application, including templates. We'll use these to keep track of what the user has already entered, and to display a message to the user if any required parameters are missing.</p>
<p>To save any entered parameters into vars, add this line right after the call to &quot;body_parameters&quot;:</p>

<pre>    var $_ =&gt; $params-&gt;{ $_ } foreach qw&lt; title summary content &gt;;
</pre>
<p>Now, let's check if any of these were not provided when the user submitted the create form:</p>

<pre>    my @missing = grep { $params-&gt;{$_} eq '' } qw&lt; title summary content &gt;;
    if( @missing ) {
        var missing =&gt; join &quot;,&quot;, @missing;
        warning &quot;Missing parameters: &quot; . var 'missing';
        forward '/create', {}, { method =&gt; 'GET' };
    }
</pre>
<p>If any of &quot;title&quot;, &quot;summary&quot;, or &quot;content&quot; are missing, we build up a message containing the list of missing parameters. We then set a variable, &quot;missing&quot;, with the message to display. Finally, we internally redirect (via the &quot;forward&quot; keyword) back to the GET route that displays our create form.</p>
<p>Your new &quot;post '/create'&quot; route should now look like this:</p>

<pre>    post '/create' =&gt; sub {
        my $params = body_parameters();
        var $_ =&gt; $params-&gt;{ $_ } foreach qw&lt; title summary content &gt;;
        my @missing = grep { $params-&gt;{$_} eq '' } qw&lt; title summary content &gt;;
        if( @missing ) {
            var missing =&gt; join &quot;,&quot;, @missing;
            warning &quot;Missing parameters: &quot; . var 'missing';
            forward '/create', {}, { method =&gt; 'GET' };
        }
        my $entry = do {
            try {
                resultset('Entry')-&gt;create( $params-&gt;as_hashref );
            }
            catch( $e ) {
                error &quot;Database error: $e&quot;;
                var error_message =&gt; 'A database error occurred; your entry could not be created',
                forward '/create', {}, { method =&gt; 'GET' };
            }
        };
        debug 'Created entry ' . $entry-&gt;id . ' for &quot;' . $entry-&gt;title . '&quot;';
        redirect uri_for &quot;/entry/&quot; . $entry-&gt;id; # redirect does not need a return
    };
</pre>
<p>These changes to our &quot;post '/create'&quot; route creates some succinct code that's easy to follow, but may not be the best for a production application. Better error handling could be added, retry logic for failed database connections doesn't exist, data validation is lacking, etc. All of these features can be added to the blog at a later time as additional exercises for the developer.</p>
<p><i>Updating the create form to show previous values</i></p>
<p>We need to adjust the create form to show the values we stashed as variables with the &quot;var&quot; keyword:</p>

<pre>    &lt;div id=&quot;create&quot;&gt;
        &lt;form method=&quot;post&quot; action=&quot;&lt;% request.uri_for('/create') %&gt;&quot;&gt;
            &lt;label for=&quot;title&quot;&gt;Title&lt;/label&gt;
            &lt;input type=&quot;text&quot; name=&quot;title&quot; id=&quot;title&quot; value=&quot;&lt;% vars.title %&gt;&quot;&gt;&lt;br&gt;
            &lt;label for=&quot;summary&quot;&gt;Summary&lt;/label&gt;
            &lt;input type=&quot;text&quot; name=&quot;summary&quot; id=&quot;summary&quot; value=&quot;&lt;% vars.summary %&gt;&quot;&gt;&lt;br&gt;
            &lt;label for=&quot;content&quot;&gt;Content&lt;/label&gt;
            &lt;textarea name=&quot;content&quot; id=&quot;content&quot; cols=&quot;50&quot; rows=&quot;10&quot;&gt;&lt;% vars.content %&gt;&lt;/textarea&gt;&lt;br&gt;
            &lt;button type=&quot;submit&quot;&gt;Save Entry&lt;/button&gt;
        &lt;/form&gt;
    &lt;/div&gt;
</pre>
<p>Variables stashed in your Dancer2 application are available via the &quot;vars&quot; hashref, such as &quot;&lt;% vars.title %&gt;&quot;. When &quot;/create&quot; displays this form, any stashed variable values will be filled in to their appropriat form element.</p> <h2>Displaying messages</h2>
<p>In our application, we created a message to display a list of any missing required fields. We also created an error message if our database operation fails. Now, we need to create a place in the layout to display them.</p>
<p>Below our menu, but above our content, add the following:</p>

<pre>    &lt;% IF vars.missing %&gt;
    &lt;div id=&quot;missing&quot;&gt;
        &lt;b&gt;Missing parameters: &lt;% vars.missing | html_entity %&gt;&lt;/b&gt;
    &lt;/div&gt;
    &lt;% END %&gt;
    &lt;% IF error_message %&gt;
    &lt;div id=&quot;error&quot;&gt;
        &lt;b&gt;Error: &lt;% vars.error_message | html_entity %&gt;&lt;/b&gt;
    &lt;/div&gt;
    &lt;% END %&gt;
</pre>
<p>This creates two message &quot;divs&quot;: one that displays missing values, and another that displays errors. Creating them separately allows us to more easily style them appropriately later.</p>
<p>Notice the &quot;IF/END&quot; blocks? This content is optional; i.e., if there are no missing fields or error messages, this markup will not be added to the rendered HTML page.</p>
<p>The layout should now look like:</p>

<pre>    &lt;!DOCTYPE html&gt;
    &lt;html lang=&quot;en&quot;&gt;
      &lt;head&gt;
        &lt;meta charset=&quot;&lt;% settings.charset %&gt;&quot;&gt;
        &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0, user-scalable=yes&quot;&gt;
        &lt;title&gt;&lt;% title %&gt;&lt;/title&gt;
        &lt;link rel=&quot;stylesheet&quot; href=&quot;&lt;% request.uri_base %&gt;/css/style.css&quot;&gt;
      &lt;/head&gt;
      &lt;body&gt;
        &lt;div id=&quot;menu&quot;&gt;
            &lt;a href=&quot;&lt;% request.uri_for('/') %&gt;&quot;&gt;List All Entries&lt;/a&gt;&amp;nbsp;|&amp;nbsp;
            &lt;a href=&quot;&lt;% request.uri_for('/create') %&gt;&quot;&gt;Create New Entry&lt;/a&gt;
        &lt;/div&gt;
        &lt;% IF vars.missing %&gt;
        &lt;div id=&quot;missing&quot;&gt;
            &lt;b&gt;Missing parameters: &lt;% vars.missing | html_entity %&gt;&lt;/b&gt;
        &lt;/div&gt;
        &lt;% END %&gt;
        &lt;% IF error_message %&gt;
        &lt;div id=&quot;error&quot;&gt;
            &lt;b&gt;Error: &lt;% vars.error_message | html_entity %&gt;&lt;/b&gt;
        &lt;/div&gt;
        &lt;% END %&gt;
        &lt;% content %&gt;
        &lt;div id=&quot;footer&quot;&gt;
        Powered by &lt;a href=&quot;https://perldancer.org/&quot;&gt;Dancer2&lt;/a&gt; &lt;% dancer_version %&gt;
        &lt;/div&gt;
      &lt;/body&gt;
    &lt;/html&gt;
</pre> <h3>Displaying Blog Data</h3>
<p>Displaying a blog entry is fairly simple; the &quot;quick_select&quot; method of Dancer2::Plugin::Database will return a database row as a hashref, which can be passed as a parameter to a template:</p>

<pre>    get '/entry/:id[Int]' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        my $entry = resultset( 'Entry' )-&gt;find( $id );
        template 'entry', { entry =&gt; $entry };
    };
</pre>
<p>You may notice the route declaration changed; Dancer2 will let you decorate a route parameter with a Type::Tiny datatype; if the provided parameter doesn't match the type expected by Dancer2, an HTTP 404 status will be returned. Any call to &quot;route_parameters&quot; is then guaranteed to have a value of the desired type.</p>
<p>We use the find() method of DBIx::Class::ResultSet to return a single row and turn it into an object, which we will reference as $entry. Should &quot;find&quot; not succeed, our template will display a message indicating so:</p>

<pre>    &lt;% IF entry %&gt;
    &lt;div id=&quot;sidebar&quot;&gt;
        &lt;h1&gt;Posted at&lt;/h1&gt;
        &lt;p&gt;&lt;% entry.created_at | html_entity %&gt;&lt;/p&gt;
        &lt;h1&gt;Summary&lt;/h1&gt;
        &lt;p&gt;&lt;% entry.summary | html_entity %&gt;&lt;/p&gt;
    &lt;/div&gt;
    &lt;div id=&quot;content&quot;&gt;
        &lt;h2&gt;&lt;% entry.title | html_entity %&gt;&lt;/h2&gt;
        &lt;p&gt;&lt;% entry.content | html_entity %&gt;&lt;/p&gt;
    &lt;% ELSE %&gt;
        &lt;p&gt;Invalid entry.&lt;/p&gt;
    &lt;% END %&gt;
    &lt;/div&gt;
</pre>
<p>By passing the resultset object directly to the template, you can call methods directly on that object to display different columns of information, such as &quot;title&quot; and &quot;content&quot;. If there is no valid entry, the &quot;ELSE&quot; section of the template will be displayed instead of the contents of the blog post.</p> <h3>Updating a blog entry</h3>
<p>To update a blog entry, we need a form that contains the values that have already been entered for a given blog post. Didn't we already do that as part of redisplaying the create form when it was missing values? Why yes we did! What if we could reuse that form for editing an existing entry? With a little bit of work, we absolutely can.</p>
<p>Rename <i>create.tt</i> to be <i>create_update.tt</i>, then replace the contents with the following:</p>

<pre>    &lt;div id=&quot;create_update&quot;&gt;
        &lt;form method=&quot;post&quot; action=&quot;&lt;% post_to %&gt;&quot;&gt;
            &lt;label for=&quot;title&quot;&gt;title&lt;/label&gt;
            &lt;input type=&quot;text&quot; name=&quot;title&quot; id=&quot;title&quot; value=&quot;&lt;% vars.title %&gt;&quot;&gt;&lt;br&gt;
            &lt;label for=&quot;summary&quot;&gt;summary&lt;/label&gt;
            &lt;input type=&quot;text&quot; name=&quot;summary&quot; id=&quot;summary&quot; value=&quot;&lt;% vars.summary %&gt;&quot;&gt;&lt;br&gt;
            &lt;label for=&quot;content&quot;&gt;content&lt;/label&gt;
            &lt;textarea name=&quot;content&quot; id=&quot;content&quot; cols=&quot;50&quot; rows=&quot;10&quot;&gt;&lt;% vars.content %&gt;&lt;/textarea&gt;&lt;br&gt;
            &lt;button type=&quot;submit&quot;&gt;Save Entry&lt;/button&gt;
        &lt;/form&gt;
    &lt;/div&gt;
</pre>
<p>The following minor changes have been made:</p>
<ul> <li>The div id was changed to reflect the form's new purpose</li> <li>The form action was changed to the template variable &quot;post_to&quot;</li>
</ul>
<p>The form action will be different based upon whether we are creating a new blog entry, or updating an existing one.</p>
<p>We need to create a route to display the form such that it is suitable for updating a blog entry:</p>

<pre>    get '/update/:id[Int]' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        my $entry = resultset( 'Entry' )-&gt;find( $id );
        var $_ =&gt; $entry-&gt;$_ foreach qw&lt; title summary content &gt;;
        template 'create_update', { post_to =&gt; uri_for &quot;/update/$id&quot; };
    };
</pre>
<p>As with our route to display a blog entry, we include the type of parameter (&quot;Int&quot;) that we expect to receive. Dancer2 will issue a 404 not found error if this parameter is something other than an integer. We also attempt to fetch the row from the &quot;entries&quot; table identified with the id passed to the application.</p>
<p>Once an entry has been retrieved, we populate the same list of variables that we did to redisplay the form when required values were missing earlier. Finally, we create the correct &quot;post_to&quot; URL for updating a blog entry, and pass it to the template.</p>
<p>As with create, we need a POST route to process the blog update:</p>

<pre>    post '/update/:id[Int]' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        my $entry = resultset( 'Entry' )-&gt;find( $id );
        if( !$entry ) {
            status 'not_found';
            return &quot;Attempt to update non-existent entry $id&quot;;
        }
        my $params = body_parameters();
        var $_ =&gt; $params-&gt;{ $_ } foreach qw&lt; title summary content &gt;;
        my @missing = grep { $params-&gt;{$_} eq '' } qw&lt; title summary content &gt;;
        if( @missing ) {
            var missing =&gt; join &quot;,&quot;, @missing;
            warning &quot;Missing parameters: &quot; . var 'missing';
            forward &quot;/update/$id&quot;, {}, { method =&gt; 'GET' };
        }
        try {
            $entry-&gt;update( $params-&gt;as_hashref );
        }
        catch( $e ) {
            error &quot;Database error: $e&quot;;
            var error_message =&gt; 'A database error occurred; your entry could not be updated',
            forward &quot;/update/$id&quot;, {}, { method =&gt; 'GET' };
        }
        redirect uri_for &quot;/entry/&quot; . $entry-&gt;id; # redirect does not need a return
    };
</pre>
<p>An additional check exists here that was unnecessary for create: a check to ensure the blog post to update actually exists. If it doesn't, the proper response is to issue a 404 not found response to the user:</p>

<pre>    if( !$entry ) {
        status 'not_found';
        return &quot;Attempt to update non-existent entry $id&quot;;
    }
</pre>
<p>The &quot;status&quot; keyword sets the proper response code in the response header, and the message in the &quot;return&quot; sends additional information back to the user.</p>
<p>Once the proper blog entry has been loaded, the exact same logic needed to create an entry applies to updating one.</p>
<p><i>Updating the create form's </i><i>&quot;post_to&quot;</i></p>
<p>Simply call &quot;uri_for&quot; in our route, then pass the resulting value to <i>create_update.tt</i>:</p>

<pre>    get '/create' =&gt; sub {
        # Vars are passed to templates automatically
        template 'create_update', { post_to =&gt; uri_for '/create' };
    };
</pre> <h3>Deleting a Blog Entry</h3>
<p>A simple GET route is needed to display information about the route to be deleted:</p>

<pre>    get '/delete/:id[Int]' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        my $entry = resultset( 'Entry' )-&gt;find( $id );
        template 'delete', { entry =&gt; $entry };
    };
</pre>
<p>We require a single route parameter: an integer that represents the ID of the blog post we wish to delete. We then attempt to load that entry from the database with the find() method of DBIx::Class::ResultSet, then dump it to our earlier delete template.</p>
<p>Speaking of which, let's modify our template to use methods on our resultset object:</p>

<pre>    &lt;% IF entry %&gt;
    &lt;div id=&quot;delete&quot;&gt;
        &lt;form method=&quot;post&quot; action=&quot;&lt;% request.uri_for('/delete/' _ entry.id) %&gt;&quot;&gt;
            &lt;p&gt;Delete entry &lt;% entry.id %&gt;. Are you sure?&lt;/p&gt;
            &lt;div&gt;
                &lt;input type=&quot;radio&quot; id=&quot;yes&quot; name=&quot;delete_it&quot; value=&quot;yes&quot;&gt;
                &lt;label for=&quot;yes&quot;&gt;Yes&lt;/label&gt;
            &lt;/div&gt;
            &lt;div class=&quot;form-check&quot;&gt;
                &lt;input type=&quot;radio&quot; id=&quot;no&quot; name=&quot;delete_it&quot; value=&quot;no&quot;&gt;
                &lt;label for=&quot;no&quot;&gt;No&lt;/label&gt;
            &lt;/div&gt;&lt;br&gt;
            &lt;button type=&quot;submit&quot;&gt;Delete Entry&lt;/button&gt;
        &lt;/form&gt;
    &lt;% ELSE %&gt;
        &lt;p&gt;Invalid entry.&lt;/p&gt;
    &lt;% END %&gt;
    &lt;/div&gt;
</pre>
<p>Any place we had been using a parameter earlier now calls a corresponding method on the &quot;entry&quot; object. We've also added a check to display a message if an invalid entry ID was provided.</p>
<p>Now, let's write the code to actually perform the delete:</p>

<pre>    post '/delete/:id[Int]' sub {
        my $id = route_parameters-&gt;get('id');
        my $entry = resultset( 'Entry' )-&gt;find( $id );
        if( !$entry ) {
            status 'not_found';
            return &quot;Attempt to delete non-existent entry $id&quot;;
        }
        # Always default to not destroying data
        my $delete_it = body_parameters-&gt;get('delete_it') // 0;
        if( $delete_it ) {
            $entry-&gt;delete;
            redirect uri_for &quot;/&quot;;
        } else {
            # Display our entry again
            redirect uri_for &quot;/entry/$id&quot;;
        }
    };
</pre>
<p>This uses all of the same techniques and logic we've built previously:</p>
<ul> <li>A route definition that checks the datatype of the ID</li> <li>A check to ensure a blog post with that ID exists</li> <li>The code to safely perform a delete <p>Once a resultset object has been instantiated, calling the &quot;delete&quot; method removes it from the database.</p> </li> <li>Code to redirect to the entry display if the post isn't deleted</li>
</ul> <h3>Implementation Recap</h3>
<p>At this point, we've built an app that allows a user to perform the following tasks when writing a blog:</p>
<ul> <li>Creating an entry</li> <li>Editing an existing entry</li> <li>Deleting an entry</li> <li>Listing all blog entries</li> <li>Displaying a single entry</li>
</ul>
<p>Congratulations - you've added all the basic functionality! Now, let's secure critical functions of this blog by putting a login in front of them.</p> <h2>Authentication</h2>
<p>Now that the core functionality is done, we need to secure critical functions; visitors shouldn't be allowed to create or modify content, only authorized users of the Danceyland blog. Dancer2 has several plugins available that help you to add user authentication to your applications; for the Danceyland blog, our needs are rather simple, and so we will use Dancer2::Plugin::Auth::Tiny as our authentication system of choice.</p>
<p>Dancer2::Plugin::Auth::Tiny provides some additional syntax to let us easily specify which routes require a logged in user and which do not. It also provides a bit of scaffolding to help us build the actual login procedure. We'll come back to this in a bit.</p>
<p>We need a way to keep track of who the logged in user is. For that, we're going to need to set up and work with sessions.</p> <h3>Sessions</h3>
<p>Sessions allow us to introduce persistence in our web applications. This manifests itself in many different ways, be it remembering the currently logged in user, or remembering form entries between pages on a multi-page form. Sessions give us a mechanism for &quot;remembering&quot; things.</p>
<p>Sessions require a storage mechanism to power them. Some common storage engines for sessions include memory caches, files, and databases (SQL and NoSQL both).</p>
<p>While sessions are generally managed server side, they can also be found client side in secure cookies and browser local storage.</p>
<p>For purposes of this tutorial, we're going to use Dancer2's YAML session engine, Dancer2::Session::YAML. By keeping our sessions in YAML, it's easy to look at the contents of a session while we are developing and debugging the blog.</p>
<p><i>Setting Up a Session Engine</i></p>
<p>Session engines work much like template engines; there require a little bit of setup in your application's config file, and then they are available for use throughout the application.</p>
<p>To set up the YAML session engine, add the following to your <i>config.yml</i>:</p>

<pre>    session: &quot;YAML&quot;
    engines:
      session:
        YAML:
          cookie_name: dlblog.session
</pre>
<p>You can only have one &quot;engines&quot; section, so this should be combined with your existing template configuration. The section should now look like:</p>

<pre>    template: &quot;template_toolkit&quot;
    session: &quot;YAML&quot;
    engines:
      template:
        template_toolkit:
          # Note: start_tag and end_tag are regexes
          start_tag: '&lt;%'
          end_tag:   '%&gt;'
      session:
        YAML:
          cookie_name: dlblog.session
</pre>
<p><i>Storing and Retrieving Session Data</i></p>
<p>We can use our session to store information across multiple requests.</p>
<p>Store session data with the &quot;session&quot; keyword:</p>

<pre>    session user =&gt; 'admin';
</pre>
<p>Retrieving session data can also be done with the &quot;session&quot; keyword:</p>

<pre>    my $user = session 'user';
</pre>
<p>You can verify the username was written to the session by looking at the session file created on disk. If you look in your project directory, you'll notice a new <i>sessions/</i> directory. There should now be exactly one file there: your current session. Run the following:</p>

<pre>    $ cat sessions/&lt;some session id&gt;.yml
</pre>
<p>You'll have a file that looks like:</p>

<pre>    ---
    user: admin
</pre>
<p>The session filename matches the session ID, which is stored in a cookie that is delivered to the client browser when your application is accessed. If you have the browser developer tools open when you access your development site, you can inspect the cookie and see for yourself.</p>
<p>YAML files are great for sessions while developing, but they are not a good choice for production. We'll examine some other options when we discuss deploying to production later in this tutorial.</p> <h3>Storing application users</h3>
<p>Since we're already using a database to store our blog contents, it only makes sense to track our application users there, too. Let's create a simplistic table to store user data in <i>db/users.sql</i>:</p>

<pre>    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username VARCHAR NOT NULL UNIQUE,
        password VARCHAR NOT NULL
    );
</pre>
<p>Then run this from our shell:</p>

<pre>    sqlite3 db/dlblog.db &lt; db/users.sql
</pre>
<p>By declaring password to be an unbounded varchar field, we allow for passwords or passphrases of any length. Notice we don't track admin status, rights, or anything of the like - if you can log in, you can administer the blog.</p>
<p>We'll need to regenerate the DBIx::Class::Result classes so we can create objects that represent users. Run the following in your shell from the project directory:</p>

<pre>    dbicdump -o dump_directory=./lib \
        -o components='[&quot;InflateColumn::DateTime&quot;]' \
        DLBlog::Schema dbi:SQLite:db/dlblog.db '{ quote_char =&gt; &quot;\&quot;&quot; }'
</pre>
<p>You should have an additional source file in your project directory now, <i>lib/DLBlog/Schema/Result/User.pm</i>.</p> <h3>Password management with Dancer2::Plugin::CryptPassphrase</h3>
<p>It is best practice to store passwords encrypted, less someone with database access look at your &quot;users&quot; table and steal account credentials. Rather than roll our own, we'll use one of the many great options on CPAN.</p>
<p>Dancer2::Plugin::CryptPassphrase provides convenient access to Crypt::Passphrase in your Dancer2 applications. We'll use the latter to generate a password hash for any new users we create.</p>
<p>Install the above modules:</p>

<pre>    cpanm Dancer2::Plugin::CryptPassphrase
</pre>
<p>and add the module to your <i>cpanfile</i>:</p>

<pre>    requires &quot;Dancer2::Plugin::CryptPassphrase&quot;;
</pre>
<p>This extension requires configuration as to which password encoder to use. Add this to the &quot;plugins&quot; section of the <i>environments/development.yml</i> file:</p>

<pre>  CryptPassphrase:
    encoder:
      module: Argon2
      parallelism: 2
</pre>
<p>From your shell, running the following will produce an encrypted password string:</p>

<pre>    perl -MCrypt::Passphrase -E \
        'my $auth=Crypt::Passphrase-&gt;new(encoder=&gt;&quot;Argon2&quot;); say $auth-&gt;hash_password(&quot;test&quot;)'
</pre>
<p>(substitute any other password for &quot;test&quot; you'd rather use)</p>
<p>That can then be filled in as the password value in the below SQL. From your shell:</p>

<pre>    sqlite3 db/dlblog.db
    sqlite&gt; INSERT INTO users (username, password)
    VALUES (
        'admin',
        '$argon2id$v=19$m=262144,t=3,p=1$07krd3DaNn3b9JplNPSjnA$CiFKqjqgecDiYoV0qq0QsZn2GXmORkia2YIhgn/dbBo'
    ); -- admin/test
    sqlite&gt; .quit
</pre> <h3>Dancer2::Plugin::Auth::Tiny</h3>
<p>We also need to install Dancer2::Plugin::Auth::Tiny From your shell:</p>

<pre>    cpanm Dancer2::Plugin::Auth::Tiny
</pre>
<p>Then add this to your <i>cpanfile</i>:</p>

<pre>    requires &quot;Dancer2::Plugin::Auth::Tiny&quot;;
</pre> <h3>Implementing Login</h3>
<p>We need two routes to implement the login process: a GET route to display a login form, and a POST route to process the form data. Before that, we need to include the plugins we need for authentication. Below your other &quot;use&quot; statements, add the following:</p>

<pre>    use Dancer2::Plugin::Auth::Tiny;
    use Dancer2::Plugin::CryptPassphrase;
</pre>
<p>We'll need some HTML to create a login form. Add the following to a new template file, <i>views/login.tt</i>:</p>

<pre>    &lt;div id=&quot;login&quot;&gt;
        &lt;% IF login_error %&gt;
        &lt;div&gt;
            Invalid username or password
        &lt;/div&gt;
        &lt;% END %&gt;
        &lt;form method=&quot;post&quot; action=&quot;&lt;% request.uri_for('/login') %&gt;&quot;&gt;
            &lt;div&gt;
                &lt;label for=&quot;username&quot;&gt;Username&lt;/label&gt;
                &lt;input type=&quot;text&quot; name=&quot;username&quot; id=&quot;username&quot;&gt;
            &lt;/div&gt;
            &lt;div&gt;
                &lt;label for=&quot;password&quot;&gt;Password&lt;/label&gt;
                &lt;input type=&quot;password&quot; name=&quot;password&quot; id=&quot;password&quot;&gt;
            &lt;/div&gt;
            &lt;input type=&quot;hidden&quot; name=&quot;return_url&quot; id=&quot;return_url&quot; value=&quot;&lt;% return_url %&gt;&quot;&gt;
            &lt;button type=&quot;submit&quot;&gt;Login&lt;/button&gt;
        &lt;/form&gt;
    &lt;/div&gt;
</pre>
<p>Next, we need a route to display the login template:</p>

<pre>    get '/login' =&gt; sub {
        template 'login' =&gt; { return_url =&gt; params-&gt;{ return_url } };
    };
</pre>
<p>If the user tries to access a route that requires a login, and they aren't currently logged in, they are redirected to this &quot;get '/login'&quot; route, and the URL they originally accessed is stored in a generic parameter named &quot;return_url&quot;. Upon a successful login attempt, the user will be redirected to the page they were originally trying to gain access to. &quot;return_url&quot; is stored in the form as a hidden field.</p>
<p>Finally, when a login request is submitted, we attempt to validate the login request via a POST route:</p>

<pre>    post '/login' =&gt; sub {
        my $username = body_parameters-&gt;get('username');
        my $password = body_parameters-&gt;get('password');
        my $return_url = body_parameters-&gt;get('return_url');
        my $user = resultset( 'User' )-&gt;find({ username =&gt; $username });
        if ( $user and verify_password( $password, $user-&gt;password) ) {
            app-&gt;change_session_id;
            session user =&gt; $username;
            info &quot;$username successfully logged in&quot;;
            return redirect $return_url || '/';
        }
        else {
            warning &quot;Failed login attempt for $username&quot;;
            template 'login' =&gt; { login_error =&gt; 1, return_url =&gt; $return_url };
        }
    };
</pre>
<p>We read the form values passed as body parameters, and attempt to look up a user with the provided username using find() with a special invokation; this time, we want to specifically attempt to find a single row based on the value provided to the &quot;username&quot; column.</p>
<p>If a user is found, we use the verify_password() function from Crypt::Passphrase (provided via Dancer2::Plugin::CryptPassphrase) to try to compare password hashes; the passwords themselves are never directly checked against one another. Instead, the password entered by the user is hashed using the same algorithm as when the password was hashed and stored in the database. verify_password() takes two arguments: the password the user entered, and the password hash we previously saved (stored in &quot;$user-&gt;password&quot;). If the hashes match, we have validated our user, and we can proceed to log them in.</p>
<p>This is where our session comes into play. We can store the name of the user that just authenticated in our session. Any time this user visits the site again, the session engine looks for a valid session with the ID provied in the cookie, and if a session is found, our application will look up the name of the user stored in that session; further activity will be tracked as that logged in user.</p>
<p>To accomplish this, we first should generate a new session ID as a matter of good practice. Since the level of security granted is changing, using a new session ID guarantees another browser or user that may have the same session ID isn't accidentally granted admin permissions to our app (this practice stops a whole class of attacks against your webapp).</p>
<p>Next, we stash the logged in username in our session via the &quot;session&quot; keyword, log an audit message (at the &quot;info&quot; level) that says a user logged in, and finally redirect them to their intended location (or, back to the post listing by default). On future requests, this browser will be treated as being logged in as the provided username.</p>
<p>If the password check isn't successful, best practice is to log a message saying a login attempt failed, then redisplaying the login page with an error.</p> <h3>Implementing Logout</h3>
<p>To logout a user, we need to remove the session for the logged in user, which creates a new session (containing no information about a logged in user) and issues a new cookie with the new session ID.</p>
<p>All that is needed is a simple GET route:</p>

<pre>    get '/logout' =&gt; sub {
        app-&gt;destroy_session;
        redirect uri_for &quot;/&quot;;
    };
</pre>
<p>In this route, we ask Dancer2 to destroy the user's session, then redirect them to the landing page. When the landing page request is served, a new session is created, and a new cookie delivered to the user's browser.</p> <h3>Securing Routes</h3>
<p>We earlier established that blog maintenance capabilities should be restricted to logged in/authenticated admin users. For the Danceyland blog, this amounts to:</p>
<ul> <li>Create</li> <li>Update</li> <li>Delete</li>
</ul>
<p>Dancer2::Plugin::Auth::Tiny provides us with a little syntactic sugar to make this happen: &quot;needs login&quot;.</p>
<p>You can decorate the appropriate routes as such:</p>

<pre>    get '/create' =&gt; needs login =&gt; sub {
</pre>
<p>This tells Dancer2 that when this route is accessed, if we don't have a logged in user, redirect them to the &quot;/login&quot; route.</p> <h3>Recap</h3>
<p>Your finished application code should look like this:</p>

<pre>    package DLBlog;
    use Dancer2;
    use Dancer2::Plugin::DBIx::Class;
    use Dancer2::Plugin::Auth::Tiny;
    use Dancer2::Plugin::CryptPassphrase;
    use Feature::Compat::Try;
    get '/' =&gt; sub {
        # Give us the most recent first
        my @entries = resultset('Entry')-&gt;search(
            {},
            { order_by =&gt; { -desc =&gt; 'created_at' } },
        )-&gt;all;
        template 'index', { entries =&gt; \@entries };
    };
    get '/entry/:id[Int]' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        my $entry = resultset( 'Entry' )-&gt;find( $id );
        template 'entry', { entry =&gt; $entry };
    };
    get '/create' =&gt; needs login =&gt; sub {
        # Vars are passed to templates automatically
        template 'create_update', { post_to =&gt; uri_for '/create' };
    };
    post '/create' =&gt; needs login =&gt; sub {
        my $params = body_parameters();
        var $_ =&gt; $params-&gt;{ $_ } foreach qw&lt; title summary content &gt;;
        my @missing = grep { $params-&gt;{$_} eq '' } qw&lt; title summary content &gt;;
        if( @missing ) {
            var missing =&gt; join &quot;,&quot;, @missing;
            warning &quot;Missing parameters: &quot; . var 'missing';
            forward '/create', {}, { method =&gt; 'GET' };
        }
        my $entry = do {
            try {
                resultset('Entry')-&gt;create( $params-&gt;as_hashref );
            }
            catch( $e ) {
                error &quot;Database error: $e&quot;;
                var error_message =&gt; 'A database error occurred; your entry could not be created',
                forward '/create', {}, { method =&gt; 'GET' };
            }
        };
        debug 'Created entry ' . $entry-&gt;id . ' for &quot;' . $entry-&gt;title . '&quot;';
        redirect uri_for &quot;/entry/&quot; . $entry-&gt;id; # redirect does not need a return
    };
    get '/update/:id[Int]' =&gt; needs login =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        my $entry = resultset( 'Entry' )-&gt;find( $id );
        var $_ =&gt; $entry-&gt;$_ foreach qw&lt; title summary content &gt;;
        template 'create_update', { post_to =&gt; uri_for &quot;/update/$id&quot; };
    };
    post '/update/:id[Int]' =&gt; needs login =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        my $entry = resultset( 'Entry' )-&gt;find( $id );
        if( !$entry ) {
            status 'not_found';
            return &quot;Attempt to update non-existent entry $id&quot;;
        }
        my $params = body_parameters();
        var $_ =&gt; $params-&gt;{ $_ } foreach qw&lt; title summary content &gt;;
        my @missing = grep { $params-&gt;{$_} eq '' } qw&lt; title summary content &gt;;
        if( @missing ) {
            var missing =&gt; join &quot;,&quot;, @missing;
            warning &quot;Missing parameters: &quot; . var 'missing';
            forward &quot;/update/$id&quot;, {}, { method =&gt; 'GET' };
        }
        try {
            $entry-&gt;update( $params-&gt;as_hashref );
        }
        catch( $e ) {
            error &quot;Database error: $e&quot;;
            var error_message =&gt; 'A database error occurred; your entry could not be updated',
            forward &quot;/update/$id&quot;, {}, { method =&gt; 'GET' };
        }
        debug 'Updated entry ' . $entry-&gt;id . ' for &quot;' . $entry-&gt;title . '&quot;';
        redirect uri_for &quot;/entry/&quot; . $entry-&gt;id; # redirect does not need a return
    };
    get '/delete/:id[Int]' =&gt; needs login =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        my $entry = resultset( 'Entry' )-&gt;find( $id );
        template 'delete', { entry =&gt; $entry };
    };
    post '/delete/:id[Int]' =&gt; needs login =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        my $entry = resultset( 'Entry' )-&gt;find( $id );
        if( !$entry ) {
            status 'not_found';
            return &quot;Attempt to delete non-existent entry $id&quot;;
        }
        # Always default to not destroying data
        my $delete_it = body_parameters-&gt;get('delete_it') // 0;
        if( $delete_it ) {
            $entry-&gt;delete;
            redirect uri_for &quot;/&quot;;
        } else {
            # Display our entry again
            redirect uri_for &quot;/entry/$id&quot;;
        }
    };
    get '/login' =&gt; sub {
        template 'login' =&gt; { return_url =&gt; params-&gt;{ return_url } };
    };
    post '/login' =&gt; sub {
        my $username = body_parameters-&gt;get('username');
        my $password = body_parameters-&gt;get('password');
        my $return_url = body_parameters-&gt;get('return_url');
        my $user = resultset( 'User' )-&gt;find({ username =&gt; $username });
        if ( $user and verify_password( $password, $user-&gt;password) ) {
            app-&gt;change_session_id;
            session user =&gt; $username;
            info &quot;$username successfully logged in&quot;;
            return redirect $return_url || '/';
        }
        else {
            warning &quot;Failed login attempt for $username&quot;;
            template 'login' =&gt; { login_error =&gt; 1, return_url =&gt; $return_url };
        }
    };
    get '/logout' =&gt; sub {
        app-&gt;destroy_session;
        redirect uri_for &quot;/&quot;;
    };
    true;
</pre> <h2>Finishing Touches</h2>
<p>At this point, Danceyland has a fully functional blog engine, and your users are chomping at the bit to start using it. Before we let them loose on your new creation, let's pretty it up, write some tests, and get it deployed to a production environment.</p> <h3>Adding some style</h3>
<p>We've written all of our views up to this point with basic HTML; no effort has been made to style our blog or make it attractive. That is beyond the scope of this tutorial.</p>
<p>If you clone the tutorial repository, you'll notice that all views have styling markup that isn't provided in the tutorial. This was done to show you one way styling could be done, and to give you an attractive example application to learn from.</p>
<p>Bootstrap &lt;https://getbootstrap.com&gt; was used to provide styling for the tutorial; it's well known, easy to understand, and easy to find help for. If you want to learn more about how Bootstrap works, check out their website for more details.</p> <h2>Testing Your Application</h2>
<p>When developing your application, writing and running tests helps you work through difficult parts of your application, and allows you to verify that your Dancer2 application is behaving as you designed it to. In a production environment, running tests before installation or upgrade help ensure there are no surprises when you start/restart the application server. Let's see how we can write some basic functionality tests.</p> <h3>Using Test::WWW::Mechanize::PSGI</h3>
<p>Test::WWW::Mechanize::PSGI lets us test our Dancer2 applications without having to spin up a test web server. It is loaded with convenience methods to make it easy to navigate and test our Plack/PSGI applications. Run the following to install this from your shell:</p>

<pre>    cpanm Test::WWW::Mechanize::PSGI
</pre>
<p>It must also be added to the &quot;on &quot;test&quot;&quot; section of your <i>cpanfile</i>:</p>

<pre>    requires &quot;Test::WWW::Mechanize::PSGI&quot; =&gt; &quot;0&quot;;
</pre>
<p>Before we do any testing for our blog, we'll need to create some testing infrastructure so we don't step on any of our production or test data. We need a testing database to run tests against so we don't corrupt other development or production data. In your shell, run the following:</p>

<pre>    mkdir t/db
    cp db/dlblog.db t/db/test.db
</pre>
<p>(or, you can use the test database that ships with the DLBlog GitHub repository)</p>
<p>You'll also need a config file that is representative of your testing environment. Create <i>environments/test.yml</i> and add the following:</p>

<pre>    logger: &quot;console&quot;
    log: &quot;warning&quot;
    show_stacktrace: 0
    no_server_tokens: 1
    plugins:
      DBIx::Class:
        default:
          dsn: &quot;dbi:SQLite:dbname=t/db/test.db&quot;
          schema_class: &quot;DLBlog::Schema&quot;
          dbi_params:
            RaiseError: 1
            AutoCommit: 1
      CryptPassphrase:
        encoder:
          module: Argon2
          parallelism: 2
</pre>
<p>This is a hybrid of your production and development configs:</p>
<ul> <li>It still logs to the console, but at a higher level so only errors are seen</li> <li>We hide any stacktraces and disable server tokens/headers</li> <li>We tell DBIx::Class to look at our test database</li>
</ul>
<p>To run the default tests from your shell:</p>

<pre>    DANCER_ENVIRONMENT=test prove -lv
</pre>
<p>This runs all tests in the <i>t/</i> subdirectory with maximum verbosity, and runs with our test environment configuration.</p>
<p>Dancer2 creates applications with two default tests. The first, <i>t/001_base.t</i>, ensures that your Dancer2 application compiles successfully without errors. The other test, <i>t/002_index_route.t</i>, ensures that the default route of your application is accessible. These are the two most basic tests an application can have, and validate very little about the functionality of your app. We're going to make two new tests: one just to test the nuances of the login process (as security is critical), and another to test basic blog functionality.</p> <h3>Login Tests</h3>
<p>Let's verify the login process behaves as intended. Edit <i>t/003_login.t</i> and add the following:</p>

<pre>    use strict;
    use warnings;
    use Test::More;
    use Test::WWW::Mechanize::PSGI;
    use DLBlog;
    my $mech = Test::WWW::Mechanize::PSGI-&gt;new(
        app =&gt; DLBlog-&gt;to_app,
    );
    $mech-&gt;get_ok('/create', 'Got /create while not logged in');
    $mech-&gt;content_contains('Password', '...and was presented with a login page');
    $mech-&gt;submit_form_ok({
        fields =&gt; {
            username =&gt; 'admin',
            password =&gt; 'foobar',
        }}, '...which we gave invalid credentials');
    $mech-&gt;content_contains('Invalid username or password', '...and gave us an appropriate error');
    $mech-&gt;submit_form_ok({
        fields =&gt; {
            username =&gt; 'admin',
            password =&gt; 'test',
        }}, '...so we give it real credentials');
    $mech-&gt;content_contains('form', '...and get something that looks like the create form' );
    $mech-&gt;content_contains('Content', 'Confirmed this is the create form');
    done_testing;
</pre>
<p>We load two test modules: Test::More, which provides a basic set of test functionality, and Test::WWW::Mechanize::PSGI, which will do all our heavy lifting.</p>
<p>To start, we need to create an instance of a Mechanize object:</p>

<pre>    my $mech = Test::WWW::Mechanize::PSGI-&gt;new(
        app =&gt; DLBlog-&gt;to_app,
    );
</pre>
<p>This creates an instance of the Mechanize user agent, and points it at an instance of the Danceyland blog app (&quot;DLBlog&quot;).</p>
<p>We've specified that some routes can't be accessed by unauthorized/non-logged in users. Let's test this:</p>

<pre>    $mech-&gt;get_ok('/create', 'Got /create while not logged in');
    $mech-&gt;content_contains('Password', '...and was presented with a login page');
</pre>
<p>This tests the &quot;needs login&quot; condition on the &quot;/create&quot; route. We should be taken to a login page if we haven't logged in. &quot;get_ok&quot; ensures the route is accessible, and &quot;content_contains&quot; looks for a password field.</p>
<p>We should get an error message for a failed login attempt. Let's stuff the form with invalid credentials and verify that:</p>

<pre>    $mech-&gt;submit_form_ok({
        fields =&gt; {
            username =&gt; 'admin',
            password =&gt; 'foobar',
        }}, '...which we gave invalid credentials');
    $mech-&gt;content_contains('Invalid username or password', '...and gave us an appropriate error');
</pre>
<p>&quot;submit_form_ok&quot; takes a hashref of fields and puts the specified values into them, then clicks the appropriate submit button. We then check the resulting page content to confirm that we do, in fact, see the invalid username/password error message.</p>
<p>We know that login handles failed attempts ok now. How about a login with valid credentials&gt;</p>

<pre>    $mech-&gt;submit_form_ok({
        fields =&gt; {
            username =&gt; 'admin',
            password =&gt; 'test',
        }}, '...so we give it real credentials');
    $mech-&gt;content_contains('form', '...and get something that looks like the create form' );
    $mech-&gt;content_contains('Content', 'Confirmed this is the create form');
</pre>
<p>We pass the default admin/test credentials, then look at the page we're taken to. The create page should have a form, and one of the fields should be named Content. &quot;content_contains&quot; looks for both of these on the resulting page, and passes if they are present.</p>
<p>Finally, we need to say we're done running tests:</p>

<pre>    done_testing;
</pre>
<p>Now that it's done, let's run just this one test. From your shell:</p>

<pre>    DANCER_ENVIRONMENT=test prove -lv t/003_login.t
</pre>
<p>And you should see the following output:</p>

<pre>    t/003_login.t ..
    ok 1 - Got /create while not logged in
    ok 2 - ...and was presented with a login page
    [DLBlog:2287783] warning @2025-02-06 22:34:25&gt; Failed login attempt for admin in /path/to/DLBlog/lib/DLBlog.pm l. 134
    ok 3 - ...which we gave invalid credentials
    ok 4 - ...and gave us an appropriate error
    ok 5 - ...so we give it real credentials
    ok 6 - ...and get something that looks like the create form
    ok 7 - Confirmed this is the create form
    1..7
    ok
    All tests successful.
    Files=1, Tests=7,  1 wallclock secs ( 0.02 usr  0.00 sys +  0.92 cusr  0.10 csys =  1.04 CPU)
    Result: PASS
</pre>
<p>The labels help us see which tests are running, making it easier to examine failures when they happen. You'll see a log message produced when our login attempt failed, and a &quot;PASS&quot; at the end showing all tests were successfully run.</p> <h3>Blog Tests</h3>
<p>Using the same techniques we learned writing the login test, we'll make a test for basic blog functionality. The complete test will run through a basic workflow of the Danceyland blog:</p>
<ul> <li>Login</li> <li>Create an entry</li> <li>Edit an entry</li> <li>Delete an entry</li>
</ul>
<p>Add the following to <i>t/004_blog.t</i> in your project directory:</p>

<pre>    use strict;
    use warnings;
    use Test::More;
    use Test::WWW::Mechanize::PSGI;
    use DLBlog;
    my $mech = Test::WWW::Mechanize::PSGI-&gt;new(
        app =&gt; DLBlog-&gt;to_app,
    );
    subtest 'Landing page' =&gt; sub {
        $mech-&gt;get_ok('/', 'Got landing page');
        $mech-&gt;title_is('Danceyland Blog', '...for our blog');
        $mech-&gt;content_contains('Test Blog Post','...and it has a test post');
    };
    subtest 'Login' =&gt; sub {
        $mech-&gt;get_ok('/login', 'Visit login page to make some changes');
        $mech-&gt;submit_form_ok({
            fields =&gt; {
                username =&gt; 'admin',
                password =&gt; 'test',
            }}, '...so we give it a user');
    };
    subtest 'Create' =&gt; sub {
        $mech-&gt;get_ok('/create', 'Write a new blog post');
        $mech-&gt;submit_form_ok({
            fields =&gt; {
                title =&gt; 'Another Test Post',
                summary =&gt; 'Writing a blog post can be done by tests too',
                content =&gt; 'You can create blog entries programmatically with Perl!',
            }}, '...then write another post');
        $mech-&gt;base_like( qr&lt;/entry/\d+$&gt;, '...and get redirected to the new entry' );
    };
    my $entry_id;
    subtest 'Update' =&gt; sub {
        ($entry_id) = $mech-&gt;uri =~ m&lt;/(\d+)$&gt;;
        $mech-&gt;get_ok(&quot;/update/$entry_id&quot;, 'Navigating to the update page for this post');
        $mech-&gt;submit_form_ok({
            fields =&gt; {
                title =&gt; 'Yet ANOTHER Test Post',
            }}, '...then update yet another post');
        $mech-&gt;base_like( qr&lt;/entry/${entry_id}$&gt;, '...and get redirected to the entry page' );
        $mech-&gt;has_tag('h1','Yet ANOTHER Test Post', '...and it has the updated title');
    };
    subtest 'Delete' =&gt; sub {
        $mech-&gt;get_ok(&quot;/delete/$entry_id&quot;, &quot;Go delete page for new entry&quot;);
        $mech-&gt;submit_form_ok({
            fields =&gt; {
                delete_it =&gt; 'yes',
            }}, '...then delete it!');
        $mech-&gt;get_ok(&quot;/entry/$entry_id&quot;, '...then try to navigate to the entry');
        $mech-&gt;content_contains('Invalid entry','...and see the post is no longer there');
    };
    done_testing;
</pre>
<p>You'll notice that this time we have organized tests into multiple subtests that keep related tests together. While this isn't necessary, it can be helpful when working on large test files.</p>
<p>This test introduces us to some additional types of tests:</p>
<ul> <li>&quot;base_like&quot; <p>This test method examines the resulting URL from the previous Mechanize operation. In the &quot;Create&quot; subtest, we submit a blog entry, and we should be taken to the view page for the new entry. By checking the resulting URL, we can verify that we were taken to the view page after the post was created.</p> </li> <li>&quot;uri&quot; <p>This returns the full URI of the previous Mechanize operation. From this URI, we can extract the ID of the last blog entry we created. We'll need this to test the update and delete operations.</p> </li> <li>&quot;has_tag&quot; <p>This method looks for a tag matching the type specified, and checks to see if the text in that tag matches what is specified in the test. Our &quot;h1&quot; on the entry page should have the blog post title, and in the update test, we check to see that the updated title is present.</p> </li>
</ul>
<p>Run the test from your shell:</p>

<pre>    DANCER_ENVIRONMENT=test prove -lv t/004_blog.t
</pre>
<p>And you should see the following output:</p>

<pre>    t/004_blog.t ..
    # Subtest: Landing page
        ok 1 - Got landing page
        ok 2 - ...for our blog
        ok 3 - ...and it has a test post
        1..3
    ok 1 - Landing page
    # Subtest: Login
        ok 1 - Visit login page to make some changes
        ok 2 - ...so we give it a user
        1..2
    ok 2 - Login
    # Subtest: Create
        ok 1 - Write a new blog post
        ok 2 - ...then write another post
        ok 3 - ...and get redirected to the new entry
        1..3
    ok 3 - Create
    # Subtest: Update
        ok 1 - Navigating to the update page for this post
        ok 2 - ...then update yet another post
        ok 3 - ...and get redirected to the entry page
        ok 4 - ...and it has the updated title
        1..4
    ok 4 - Update
    # Subtest: Delete
        ok 1 - Go delete page for new entry
        ok 2 - ...then delete it!
        ok 3 - ...then try to navigate to the entry
        ok 4 - ...and see the post is no longer there
        1..4
    ok 5 - Delete
    1..5
    ok
    All tests successful.
    Files=1, Tests=5,  1 wallclock secs ( 0.01 usr  0.01 sys +  0.77 cusr  0.10 csys =  0.89 CPU)
    Result: PASS
</pre>
<p>You'll notice that not only is the code conveniently grouped by subtest, but so is the output.</p>
<p>There's a lot more you can test still. Look for some additional ideas at the end of this tutorial.</p> <h2>Deployment</h2>
<p>We've built the application, and written some basic tests to ensure the application can function properly. Now, let's put it on a server and make it available to the public!</p> <h3>Creating Production Configuration</h3>
<p>The default Dancer2 configuration provides a lot of information to the developer to assist in debugging while creating an application. In a production environment, there's too much information being given that can be used by someone trying to compromise your application. Let's create an environment specifically for production to turn the level of detail down.</p>
<p>If you were using a database server instead of SQLite, you'd want to update database credentials in your production configuration to point to your production database server.</p>
<p>Replace your <i>environments/production.yml</i> file with the following:</p>

<pre>    # configuration file for production environment
    behind_proxy: 1
    # only log info, warning and error messsages
    log: &quot;info&quot;
    # log message to a file in logs/
    logger: &quot;file&quot;
    # hide errors
    show_stacktrace: 0
    # disable server tokens in production environments
    no_server_tokens: 1
    # Plugin configuration
    plugins:
      DBIx::Class:
        default:
          dsn: &quot;dbi:SQLite:dbname=db/dlblog.db&quot;
          schema_class: &quot;DLBlog::Schema&quot;
          dbi_params:
            RaiseError: 1
            AutoCommit: 1
      CryptPassphrase:
        encoder:
          module: Argon2
          parallelism: 2
</pre>
<p>Changes include:</p>
<ul> <li>Running behind a reverse proxy <p>We're going to deploy our application in conjunction with NGINX; running in this manner requires Dancer2 to interact and set HTTP headers differently than it would running standalone. This setting tells Dancer2 to behave as it should behind an NGINX (or other) reverse proxy.</p> </li> <li>Logging only informational or more severe messages <p>In a production environment, logging debugging and core Dancer2 messages is rarely needed.</p> </li> <li>Logging to a file <p>Servers will be running in the background, not in a console window. As such, a place to catch log messages will be needed. File logs can also be shipped to another service (such as Kibana) for analysis.</p> </li> <li>No stacktraces <p>If a fatal error occurs, the stacktraces produced by Dancer2 provide a potential attacker with information about the insides of your application. By setting &quot;show_stacktrace&quot; to 0, all errors show only the <i>public/500.html</i> page.</p> </li> <li>Disabling server tokens <p>Setting &quot;no_server_tokens&quot; prevents Dancer2 from adding the &quot;X-Powered-By&quot; header and, when using Dancer2's standalone server, from setting the &quot;Server&quot; header to the Dancer2 version.</p> <p>Does not touch the &quot;Server&quot; header when running under an external PSGI server.</p> </li>
</ul>
<p>Our plugin configuration remains the same from the development environment.</p> <h3>Installing the Danceyland Blog</h3>
<p>On your production server, make sure you have a version of Perl installed, and copy your project files to the server by whichever means makes sense for your situation.</p>
<p>Run the following from within the project directory to install the application's dependencies:</p>

<pre>    cpanm --installdeps . --with-test --with-all-features
</pre>
<p>Get a cup of coffee while this runs; when you come back, resolve any dependency issues, then run your tests to make sure the Danceyland blog is functional:</p>

<pre>    DANCER_ENVIRONMENT=test prove -l
</pre>
<p>Your output should resemble:</p>

<pre>    ./t/001_base.t ......... ok
    ./t/002_index_route.t .. ok
    ./t/003_login.t ........ 1/? [DLBlog:2291513] warning @2025-02-06 22:59:09&gt; Failed login attempt for admin in /path/to/DLBlog/lib/DLBlog.pm l. 134
    ./t/003_login.t ........ ok
    ./t/004_blog.t .........
    # Subtest: Landing page
    ./t/004_blog.t ......... 1/? # Subtest: Login
    ./t/004_blog.t ......... 2/? # Subtest: Create
    # Subtest: Update
    # Subtest: Delete
    ./t/004_blog.t ......... ok
    All tests successful.
    Files=4, Tests=15,  3 wallclock secs ( 0.02 usr  0.00 sys +  2.30 cusr  0.32 csys =  2.64 CPU)
    Result: PASS
</pre> <h3>Deploying with a PSGI Server</h3>
<p>&quot;plackup&quot;, by defaults, runs a development server for developing your application. It is not suitable for any public-facing deployment.</p>
<p>There are a number of great options available on the Plack &lt;https://plackperl.org/&gt; website. For our example, we'll use Starman, as it offers reasonable performance and functions on nearly any server OS.</p>
<p>We'll pair Starman with Server::Starter, which will give you a robust way to manage server processes.</p>
<p>Install both of these modules:</p>

<pre>    cpanm Starman Server::Starter
</pre>
<p>And add them to the blog's <i>cpanfile</i>:</p>

<pre>    requires &quot;Starman&quot;;
    requires &quot;Server::Starter&quot;;
</pre>
<p>Assuming we're deploying to a Debian server, the following can be used to start the Danceyland blog in the background:</p>

<pre>    sudo start_server \
        --daemonize \
        --dir=/path/to/DLBlog \
        --port=5000 \
        --log-file=/var/log/dlblog.log \
        --pid-file=/var/run/dlblog.pid \
        --status-file=/var/run/dlblog.status \
        -- plackup -s Starman--user www-data --group www-data -E production \
        bin/app.psgi
</pre>
<p>Once operational, the server can be restarted with:</p>

<pre>    start_server --restart --pid-file=/var/run/dlblog.pid --status-file=/var/run/dlblog.status
</pre>
<p>Or stopped with:</p>

<pre>    start_server --stop --pid-file=/var/run/dlblog.pid
</pre> <h3>Configuring Reverse Proxy with NGINX</h3>
<p>Finally, let's put NGINX in front of our Dancer2 application. This will improve the security and performance of our application:</p>

<pre>    server {
        listen 80;
        server_name example.com;
        location / {
            proxy_pass http://127.0.0.1:5000;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        }
    }
</pre>
<p>If this server is public facing, you should also configure it with HTTPS; &quot;https://letsencrypt.org&quot; in Let's Encrypt makes this free and easy.</p>
<p>More advanced setups are possible (like serving static content from NGINX instead of Dancer2), but that is beyond the scope of this tutorial.</p> <h2>What You've Built</h2>
<p>Congratulations! You have built a primitive but very functional blog engine that protects maintenance functions behind a user login, using Dancer2 and other plugins and modules in its ecosystem. You've learned a number of important building blocks that will be crucial for building other applications.</p> <h2>Where to Go Next</h2>
<p>This application can be used as a springboard and reference for future Dancer2 projects. There are still a number of improvements and additional features that can be added to this blog. A few ideas include:</p>
<dl> 
<dt>Paginate the list of blog entries</dt> 
<dd>After a while, the list of blog entries can get long. Using Data::Page or other Perl modules, break the list of entries into reasonable page sizes to more easily and quickly navigate.</dd> 
<dt>Add a search function to the blog</dt> 
<dd>Add a search bar to the UI, then use the search() method in DBIx::Class to find blog entries based on what the used input.</dd> 
<dt>Improve application security by sanitizing input parameters</dt> 
<dd>Using a regex or a validation framework (such as Dancer2::Plugin::DataTransposeValidator), scrub all input before using it in a database operation.</dd> 
<dt>Use database slugs in URLs instead of IDs</dt> 
<dd>A database slug is a human-readable identifier (such as a URL encoding of the entry title) that can be used to identify an entry rather than the numerical ID. They are easier to remember than IDs, are better for SEO of your content, and makes your application more secure by hiding some database implementation details from an attacker (such as a row ID).</dd> 
<dt>Move business logic to business layer; call business object from Dancer2</dt> 
<dd>In larger applications, business logic (like creating a blog post) may be put in an object (such as DBIx::Class::Result or DBIx::Class::ResultSet objects, or other Moo or Moose objects), and that object gets instantiated and called from Dancer2. This helps to decouple tasks in an application, and allows for better testing of business logic.</dd> 
<dt>Write more tests to catch error conditions for our blog</dt> 
<dd>What happens when you pass a string to a route expecting an ID? What happens when you don't fill out all the fields on the create or update pages? Write tests to check these conditions using what you've learned from writing the existing tests, and make sure the error handling behaves as expected.</dd>
</dl>
<p>For another example of a blog engine in Dancer2, check out Dancer2::Plugin::LiteBlog from our project founder, Sukria.</p>
<p>Happy Dancing!</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
