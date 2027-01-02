---
title: "Dancer::Tutorial(3)"
name: "dancer-tutorial"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-tutorial/"
description: "Dancer::Tutorial – An example to get you dancing"
---

<p>Dancer::Tutorial – An example to get you dancing</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>What is Dancer?</h2>
<p>Dancer is a &quot;micro&quot; web framework which is modeled after a Ruby framework called Sinatra &lt;http://www.sinatrarb.com&gt; that constructs web applications by building a list of HTTP verbs, URLs (called routes) and methods to handle that type of traffic to that specific URL.</p>

<pre>  use Dancer;
  get '/' =&gt; sub {
        return 'Hello World!';
  };
  start;
</pre>
<p>This example shows a single HTTP verb &quot;GET&quot; followed by the root URL &quot;/&quot; and an anonymous subroutine which returns the string &quot;Hello World!&quot; If you were to run this example, it would display &quot;Hello World!&quot; when you point your browser at &quot;http://localhost:3000&quot;.</p> <h2>How about a little more involved example?</h2>
<p>That's the reason I wrote this tutorial. While I was investigating some Python web frameworks like Flask &lt;http://flask.pocoo.org/&gt; or Bottle &lt;http://bottle.paws.de/docs/dev/index.html&gt; I enjoyed the way they explained step by step how to build an example application which was a little more involved that a trivial example.</p>
<p>Using the Flaskr &lt;https://github.com/mitsuhiko/flask/tree/master/examples/flaskr/&gt; sample application as my inspiration (OK, shamelessly plagiarised) I translated that application to the Dancer framework so I could better understand how Dancer worked. (I'm learning it too!)</p>
<p>So &quot;Dancr&quot; was born.</p>
<p>Dancr is a simple &quot;micro&quot; blog which uses the SQLite &lt;http://www.sqlite.org&gt; database engine for simplicity's sake.</p> <h2>Required perl modules</h2>
<p>Obviously you need Dancer. You also need the Template Toolkit, File::Slurp, and DBD::SQLite. These all can be installed using your CPAN client, as in:</p>

<pre>  cpan Dancer Template File::Slurp DBD::SQLite
</pre> <h2>The database</h2>
<p>We're not going to spend a lot of time on the database, as it's not really the point of this particular tutorial.</p>
<p>Create the database by running the follow from the shell:</p>

<pre>    $ cat - | sqlite3 database 
    create table if not exists entries (
        id integer primary key autoincrement,
        title string not null,
        text string not null
    );
    ^D
</pre>
<p>The above creates a single table with three columns: <i>id</i>, <i>title</i>, and <i>text</i>. The '<i>id</i>' field is the primary key and will automatically get an ID assigned by the database engine when a row is inserted.</p>
<p>We want our application to initialize the database automatically for us when we start it, so open your favorite text editor &lt;http://www.vim.org&gt; and create a file called 'dancr.pl'. We're going to put the following subroutines in that file:</p>

<pre>  sub connect_db {
    my $dbh = DBI-&gt;connect(&quot;dbi:SQLite:dbname=&quot;.setting('database')) or
       die $DBI::errstr;
    return $dbh;
  }
  sub init_db {
    my $db = connect_db();
    my $schema = read_file('./schema.sql');
    $db-&gt;do($schema) or die $db-&gt;errstr;
  }
</pre>
<p>Nothing too fancy in here, I hope. Standard DBI except for the setting('database') thing - more on that in a bit. For now, just assume that the expression evaluates to file location for the database file.</p>
<p>(Note that you may want to look at the Dancer::Plugin::Database module for an easy way to configure and manage database connections for your Dancer apps, but the above will suffice for this tutorial.)</p> <h2>Our first route handler</h2>
<p>Let's tackle our first route handler now, the one for the root URL '/'. This is what it looks like:</p>

<pre>  get '/' =&gt; sub {
    my $db = connect_db();
    my $sql = 'select id, title, text from entries order by id desc';
    my $sth = $db-&gt;prepare($sql) or die $db-&gt;errstr;
    $sth-&gt;execute or die $sth-&gt;errstr;
    template 'show_entries.tt', { 
       'msg' =&gt; get_flash(),
       'add_entry_url' =&gt; uri_for('/add'),
       'entries' =&gt; $sth-&gt;fetchall_hashref('id'),
    };
  };
</pre>
<p>As you can see, the handler is created by specifying the HTTP verb 'get' and the URL to match, '/' and finally a subroutine to do something once those conditions have been satisfied. Something you might not notice right away is the semicolon at the end of the route handler. Since the subroutine actually is a coderef, it requires a semicolon.</p>
<p>Let's take a closer look at the subroutine. The first few lines are standard DBI. The only new concept as part of Dancer is that &quot;template&quot; directive at the end of the handler. That tells Dancer to process the output through one of its templating engines. In this case, we're using Template Toolkit which offers a lot more flexibility than the simple default Dancer template engine.</p>
<p>Templates all go into the &quot;views/&quot; directory. Optionally, you can create a &quot;layout&quot; template which provides a consistent look and feel for all of your views. We'll construct our own layout template cleverly named <i>main.tt</i> a little later in this tutorial.</p>
<p>What's going on with the hashref as the second argument to the template directive? Those are all of the parameters we want to pass into our template. We have a &quot;msg&quot; field which displays a message to the user when an event happens like a new entry is posted, or the user logs in or out. It's called a &quot;flash&quot; message because we only want to display it one time, not every time the / URL is rendered.</p>
<p>The &quot;uri_for&quot; directive tells Dancer to provide a URI for that specific route, in this case, it is the route to post a new entry into the database. You might ask why we don't simply hardcode the &quot;/add&quot; URI in our application or templates. The best reason <b>not</b> to do that is because it removes a layer of flexibility on where to &quot;mount&quot; the web application. Although the application is coded to use the root URL &quot;/&quot; it might be better in the future to locate it under its own URL route (maybe &quot;/dancr&quot;?) - at that point we'd have to go through our application and the templates and update the URLs and hope we didn't miss any of them. By using the &quot;uri_for&quot; Dancer method, we can easily load the application wherever we like and not have to modify the application at all.</p>
<p>Finally, the &quot;entries&quot; field contains a hashref with the results from our database query. Those results will be rendered in the template itself, so we just pass them in.</p>
<p>So what does the <i>show_entries.tt</i> template look like? This:</p>

<pre>  &lt;% IF session.logged_in %&gt;
    &lt;form action=&quot;&lt;% add_entry_url %&gt;&quot; method=post class=add-entry&gt;
      &lt;dl&gt;
        &lt;dt&gt;Title:
        &lt;dd&gt;&lt;input type=text size=30 name=title&gt;
        &lt;dt&gt;Text:
        &lt;dd&gt;&lt;textarea name=text rows=5 cols=40&gt;&lt;/textarea&gt;
        &lt;dd&gt;&lt;input type=submit value=Share&gt;
      &lt;/dl&gt;
    &lt;/form&gt;
  &lt;% END %&gt;
  &lt;ul class=entries&gt;
  &lt;% IF entries.size %&gt;
    &lt;% FOREACH id IN entries.keys.nsort %&gt;
      &lt;li&gt;&lt;h2&gt;&lt;% entries.$id.title %&gt;&lt;/h2&gt;&lt;% entries.$id.text %&gt;
    &lt;% END %&gt;
  &lt;% ELSE %&gt;
    &lt;li&gt;&lt;em&gt;Unbelievable.  No entries here so far&lt;/em&gt;
  &lt;% END %&gt;
  &lt;/ul&gt;
</pre>
<p>Again, since this isn't a tutorial specifically about Template Toolkit, I'm going to gloss over the syntax here and just point out the section which starts with &quot;&lt;ul class=entries&gt;&quot; - this is the section where the database query results are displayed. You can also see at the very top some discussion about a session - more on that soon.</p> <h2>Other HTTP verbs</h2>
<p>There are 8 defined HTTP verbs defined in RFC 2616 &lt;http://www.w3.org/Protocols/rfc2616/rfc2616-sec9.html#sec9&gt;: OPTIONS, GET, HEAD, POST, PUT, DELETE, TRACE, CONNECT. Of these, the majority of web applications focus on the verbs which closely map to the CRUD (Create, Retrieve, Update, Delete) operations most database driven applications need to implement.</p>
<p>In addition, the &quot;PATCH&quot; verb was defined in RFC5789 &lt;http://tools.ietf.org/html/rfc5789&gt;, and is intended as a &quot;partial PUT&quot; - sending just the changes required to the entity in question. How this would be handled is down to your app, it will vary depending on the type of entity in question and the serialization in use.</p>
<p>Dancer currently supports GET, PUT/PATCH, POST, DELETE, OPTIONS which map to Retrieve, Update, Create, Delete respectively. Let's take a look now at the &quot;/add&quot; route handler which handles a POST operation.</p>

<pre>  post '/add' =&gt; sub {
     if ( not session('logged_in') ) {
        send_error(&quot;Not logged in&quot;, 401);
     }
     my $db = connect_db();
     my $sql = 'insert into entries (title, text) values (?, ?)';
     my $sth = $db-&gt;prepare($sql) or die $db-&gt;errstr;
     $sth-&gt;execute(params-&gt;{'title'}, params-&gt;{'text'}) or die $sth-&gt;errstr;
     # note: 'flash' keyword imported by Dancer::Plugin::FlashMessage, 
     # not part of Dancer core
     flash message =&gt; 'New entry posted!';
     redirect '/';
  };
</pre>
<p>As before, the HTTP verb begins the handler, followed by the route, and a subroutine to do something - in this case, it will insert a new entry into the database.</p>
<p>The first check in the subroutine is the make sure the user sending the data is logged in. If not, the application sends back an error and stops processing. Otherwise, we have standard DBI stuff. Let me insert (heh, heh) a blatant plug here for always, always using parameterized INSERTs in your application SQL statements. It's the only way to be sure your application won't be vulnerable to SQL injection. (See &lt;http://www.bobby-tables.com&gt; for correct INSERT examples in multiple languages.) Here we're using the &quot;params&quot; convenience method to pull in the parameters in the current HTTP request. (You can see the 'title' and 'text' form parameters in the <i>show_entries.tt</i> template above.) Those values are inserted into the database, then we set a flash message for the user and redirect her back to the root URL.</p> <h2>Logins and sessions</h2>
<p>Dancer comes with a simple in-memory session manager out of the box. It supports a bunch of other session engines including YAML, memcached, browser cookies and others. For this application we're going to stick with the in-memory model which works great for development and tutorials, but won't persist across server restarts or scale very well in &quot;real world&quot; production scenarios.</p> <h3>Configuration options</h3>
<p>To use sessions in our application, we have to tell Dancer to activate the session handler and initialize a session manager. To do that, we add some configuration directives toward the top of our dancr.pl file. But there are more options than just the session engine we want to set.</p>

<pre>  set 'session'      =&gt; 'Simple';
  set 'template'     =&gt; 'template_toolkit';
  set 'logger'       =&gt; 'console';
  set 'log'          =&gt; 'debug';
  set 'show_errors'  =&gt; 1;
  set 'startup_info' =&gt; 1;
  set 'warnings'     =&gt; 1;
  set 'database'     =&gt; database;
</pre>
<p>Hopefully these are fairly self-explanatory. We want the Simple session engine, the Template Toolkit template engine, logging enabled (at the 'debug' level with output to the console instead of a file), we want to show errors to the web browser, log access attempts and log Dancer warnings (instead of silently ignoring them)</p>
<p>In a more sophisticated application you would want to put these configuration options into a YAML file, but for this tutorial, we're going to keep it simple. Dancer also supports the notion of application environments meaning you can create a configuration file for your development instance, and another config file for the production environment (with things like debugging and showing errors disabled perhaps.) Dancer also doesn't impose any limits on what parameters you can set using the &quot;set&quot; syntax. For this application we're going to embed our single username and password into the application itself.</p>

<pre>  set 'username' =&gt; 'admin';
  set 'password' =&gt; 'password';
</pre>
<p>Hopefully no one will ever guess our clever password! Obviously, you will want a more sophisticated user authentication scheme in any sort of non-tutorial application but this is good enough for our purposes.</p> <h3>Logging in</h3>
<p>Now that Dancr is configured to handle sessions, let's take a look at the URL handler for the &quot;/login&quot; route.</p>

<pre>  any ['get', 'post'] =&gt; '/login' =&gt; sub {
     my $err;
     if ( request-&gt;method() eq &quot;POST&quot; ) {
       # process form input
       if ( params-&gt;{'username'} ne setting('username') ) {
         $err = &quot;Invalid username&quot;;
       }
       elsif ( params-&gt;{'password'} ne setting('password') ) {
         $err = &quot;Invalid password&quot;;
       }
       else {
         session 'logged_in' =&gt; true;
         set_flash('You are logged in.');
         return redirect '/';
       }
    }
    # display login form
    template 'login.tt', { 
      'err' =&gt; $err,
    };
  };
</pre>
<p>This is the first handler which accepts two different verb types, a GET for a human browsing to the URL and a POST for the browser to submit the user's input to the web application. Since we're handling two different verbs, we check to see what verb is in the request. If it's <b>not</b> a POST, we drop down to the &quot;template&quot; directive and display the <i>login.tt</i> template.</p>

<pre>  &lt;h2&gt;Login&lt;/h2&gt;
  &lt;% IF err %&gt;&lt;p class=error&gt;&lt;strong&gt;Error:&lt;/strong&gt; &lt;% err %&gt;&lt;% END %&gt;
  &lt;form action=&quot;&lt;% login_url %&gt;&quot; method=post&gt;
    &lt;dl&gt;
      &lt;dt&gt;Username:
      &lt;dd&gt;&lt;input type=text name=username&gt;
      &lt;dt&gt;Password:
      &lt;dd&gt;&lt;input type=password name=password&gt;
      &lt;dd&gt;&lt;input type=submit value=Login&gt;
    &lt;/dl&gt;
  &lt;/form&gt;
</pre>
<p>This is even simpler than our <i>show_entries.tt</i> template - but wait - there's a &quot;login_url&quot; template parameter and we're only passing in the &quot;err&quot; parameter. Where's the missing parameter? It's being generated and sent to the template in a &quot;before_template_render&quot; hook - we'll come back to that in a moment or two.</p>
<p>So the user fills out the <i>login.tt</i> template and submits it back to the &quot;/login&quot; route handler. We now check the user input against our application settings and if they're incorrect, we alert the user, otherwise the application starts a session and sets the &quot;logged_in&quot; session parameter to the true() value. Dancer exports both a true() and false() convenience method which we use here. After that, it's another flash message and back to the root URL handler.</p> <h3>Logging out</h3>
<p>And finally, we need a way to clear our user's session with the customary logout procedure.</p>

<pre>  get '/logout' =&gt; sub {
     session-&gt;destroy;
     set_flash('You are logged out.');
     redirect '/';
  };
</pre>
<p>&quot;session-&gt;destroy;&quot; is Dancer's way to remove a stored session. We notify the user she is logged out and route her back to the root URL once again.</p> <h2>Layout and static files</h2>
<p>We still have a missing puzzle piece or two. First, how can we use Dancer to serve our CSS stylesheet? Second, where are flash messages displayed? Third, what about the &quot;before_template_render&quot; hook?</p> <h3>Serving static files</h3>
<p>In Dancer, static files should go into the &quot;public/&quot; directory, but in the application be sure to omit the &quot;public/&quot; element from the path. For example, the stylesheet for Dancr lives in &quot;dancr/public/css/style.css&quot; but is served from &lt;http://localhost:3000/css/style.css&gt;.</p>
<p>If you wanted to build a mostly static web site you could simply write route handlers like this one:</p>

<pre>  get '/' =&gt; sub {
     send_file 'index.html';
  };
</pre>
<p>where index.html would live in your &quot;public/&quot; directory.</p>
<p>&quot;send_file&quot; does exactly what it says: it loads a static file, then sends the contents of that file to the user.</p> <h3>Layouts</h3>
<p>I mentioned near the beginning of this tutorial that it is possible to create a &quot;layout&quot; template. In Dancr, that layout is called &quot;main&quot; and it's set up by putting in a directive like this:</p>

<pre>  set layout =&gt; 'main';
</pre>
<p>near the top of your web application. What this tells Dancer's template engine is that it should look for a file called <i>main.tt</i> in &quot;dancr/views/layouts/&quot; and insert the calls from the &quot;template&quot; directive into a template parameter called &quot;content&quot;.</p>
<p>For this web application, the layout template looks like this.</p>

<pre>  &lt;!doctype html&gt;
  &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Dancr&lt;/title&gt;
    &lt;link rel=stylesheet type=text/css href=&quot;&lt;% css_url %&gt;&quot;&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div class=page&gt;
    &lt;h1&gt;Dancr&lt;/h1&gt;
       &lt;div class=metanav&gt;
       &lt;% IF not session.logged_in %&gt;
         &lt;a href=&quot;&lt;% login_url %&gt;&quot;&gt;log in&lt;/a&gt;
       &lt;% ELSE %&gt;
         &lt;a href=&quot;&lt;% logout_url %&gt;&quot;&gt;log out&lt;/a&gt;
       &lt;% END %&gt;
    &lt;/div&gt;
    &lt;% IF msg %&gt;
      &lt;div class=flash&gt; &lt;% msg %&gt; &lt;/div&gt;
    &lt;% END %&gt;
    &lt;% content %&gt;
  &lt;/div&gt;
  &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>Aha! You now see where the flash message &quot;msg&quot; parameter gets rendered. You can also see where the content from the specific route handlers is inserted (the fourth line from the bottom in the &quot;content&quot; template parameter.)</p>
<p>But what about all those other *_url template parameters?</p> <h3>Using &quot;before_template_render&quot;</h3>
<p>Dancer has various hooks &lt;http://en.wikipedia.org/wiki/Hooking&gt; which provide additional flexibility and power. The hooks available are documented in the documentation for the hook keyword; the one we're interested in here is &quot;before_template_render&quot; which provides a way to manipulate the template parameters before they're passed to the engine for processing.</p>
<p>Using this hook, we can generate and set the URIs for the &quot;/login&quot; and &quot;/logout&quot; route handlers and the URI for the stylesheet. This is handy for situations like this where there are values which are re-used consistently across all (or most) templates. This cuts down on code-duplication and makes your app easier to maintain over time since you only need to update the values in this one place instead of everywhere you render a template.</p>

<pre>  hook 'before_template_render' =&gt; sub {
     my $tokens = shift;
        
     $tokens-&gt;{'css_url'} = request-&gt;base . 'css/style.css';
     $tokens-&gt;{'login_url'} = uri_for('/login');
     $tokens-&gt;{'logout_url'} = uri_for('/logout');
  };
</pre>
<p>Here again I'm using &quot;uri_for&quot; instead of hardcoding the routes. This code block is executed before any of the templates are processed so that the template parameters have the appropriate values before being rendered.</p> <h2>Putting it all together</h2>
<p>The complete tutorial code is available on GitHub:</p>
<p>&lt;https://github.com/PerlDancer/dancer-tutorial&gt;</p>
<p>Assuming you have Git installed, you can clone the code:</p>

<pre>    git clone git://github.com/PerlDancer/dancer-tutorial.git
</pre>
<p>... then run &quot;dancer.pl&quot;.</p> <h2>Advanced route moves</h2>
<p>There's a lot more to route matching than shown here. For example, you can match routes with regular expressions, or you can match pieces of a route like &quot;/hello/:name&quot; where the &quot;:name&quot; piece magically turns into a named parameter in your handler for manipulation.</p> <h2>Happy dancing!</h2>
<p>I hope this effort has been helpful and interesting enough to get you exploring Dancer on your own. The framework is still under heavy development but it's definitely mature enough to use in a production project. Additionally, there are now a lot of great Dancer plugins which extend and enhance the capabilities of the platform.</p>
<p>Happy dancing!</p> <h2>SEE ALSO</h2>
<ul> <li>&lt;http://perldancer.org&gt;</li> <li>&lt;https://github.com/PerlDancer/Dancer&gt;</li> <li>Dancer::Plugin</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Mark R. Allen.</p>
<p>This is free software; you can redistribute it and/or modify it under the terms of either the Artistic License 2.0 or the GNU Public License version 2.</p>
<p>The CSS stylesheet is copied verbatim from the Flaskr example application and is subject to their license:</p>
<p>Copyright (c) 2010 by Armin Ronacher and contributors.</p>
<p>Some rights reserved.</p>
<p>Redistribution and use in source and binary forms of the software as well as documentation, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>The names of the contributors may not be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE AND DOCUMENTATION IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE AND DOCUMENTATION, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
