---
title: "Catalyst::Manual::Tutorial::08_Testing(3)"
name: "catalyst-manual-tutorial-08_testing"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-tutorial-08_testing/"
description: "Catalyst::Manual::Tutorial::08_Testing – Catalyst Tutorial - Chapter 8: Testing"
---

<p>Catalyst::Manual::Tutorial::08_Testing – Catalyst Tutorial - Chapter 8: Testing</p> <h2>OVERVIEW</h2>
<p>This is <b>Chapter 8 of 10</b> for the Catalyst tutorial.</p>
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
<dd><b>08_Testing</b></dd> 
<dt>9.</dt> 
<dd>Advanced CRUD</dd> 
<dt>10.</dt> 
<dd>Appendices</dd>
</dl> <h2>DESCRIPTION</h2>
<p>You may have noticed that the Catalyst Helper scripts automatically create basic &quot;.t&quot; test scripts under the &quot;t&quot; directory. This chapter of the tutorial briefly looks at how these tests can be used not only to ensure that your application is working correctly at the present time, but also provide automated regression testing as you upgrade various pieces of your application over time.</p>
<p>Source code for the tutorial in included in the <i>/home/catalyst/Final</i> directory of the Tutorial Virtual machine (one subdirectory per chapter). There are also instructions for downloading the code in Catalyst::Manual::Tutorial::01_Intro.</p>
<p>For an excellent introduction to learning the many benefits of testing your Perl applications and modules, you might want to read 'Perl Testing: A Developer's Notebook' by Ian Langworth and chromatic.</p> <h2>RUNNING THE &quot;CANNED&quot; CATALYST TESTS</h2>
<p>There are a variety of ways to run Catalyst and Perl tests (for example, &quot;perl Makefile.PL&quot; and &quot;make test&quot;), but one of the easiest is with the &quot;prove&quot; command. For example, to run all of the tests in the &quot;t&quot; directory, enter:</p>

<pre>    $ prove -wl t
</pre>
<p>There will be a lot of output because we have the &quot;-Debug&quot; flag enabled in <i>lib/MyApp.pm</i> (see the &quot;CATALYST_DEBUG=0&quot; tip below for a quick and easy way to reduce the clutter). Look for lines like this for errors:</p>

<pre>    #   Failed test 'Request should succeed'
    #   at t/controller_Books.t line 8.
    # Looks like you failed 1 test of 3.
</pre>
<p>The redirection used by the Authentication plugins will cause several failures in the default tests. You can fix this by making the following changes:</p>
<p>1) Change the line in <i>t/01app.t</i> that reads:</p>

<pre>    ok( request('/')-&gt;is_success, 'Request should succeed' );
</pre>
<p>to:</p>

<pre>    ok( request('/login')-&gt;is_success, 'Request should succeed' );
</pre>
<p>2) Change the line in <i>t/controller_Logout.t</i> that reads:</p>

<pre>    ok( request('/logout')-&gt;is_success, 'Request should succeed' );
</pre>
<p>to:</p>

<pre>    ok( request('/logout')-&gt;is_redirect, 'Request should succeed' );
</pre>
<p>3) Change the line in <i>t/controller_Books.t</i> that reads:</p>

<pre>    ok( request('/books')-&gt;is_success, 'Request should succeed' );
</pre>
<p>to:</p>

<pre>    ok( request('/books')-&gt;is_redirect, 'Request should succeed' );
</pre>
<p>4) Add the following statement to the top of <i>t/view_HTML.t</i>:</p>

<pre>    use MyApp;
</pre>
<p>As you can see in the &quot;prove&quot; command line above, the &quot;-l&quot; option (or &quot;--lib&quot; if you prefer) is used to set the location of the Catalyst &quot;lib&quot; directory. With this command, you will get all of the usual development server debug output, something most people prefer to disable while running tests cases. Although you can edit the <i>lib/MyApp.pm</i> to comment out the &quot;-Debug&quot; plugin, it's generally easier to simply set the &quot;CATALYST_DEBUG=0&quot; environment variable. For example:</p>

<pre>    $ CATALYST_DEBUG=0 prove -wl t
</pre>
<p>During the <i>t/02pod.t</i> and <i>t/03podcoverage.t</i> tests, you might notice the &quot;all skipped: set TEST_POD to enable this test&quot; warning message. To execute the Pod-related tests, add &quot;TEST_POD=1&quot; to the &quot;prove&quot; command:</p>

<pre>    $ CATALYST_DEBUG=0 TEST_POD=1 prove -wl t
</pre>
<p>If you omitted the Pod comments from any of the methods that were inserted, you might have to go back and fix them to get these tests to pass. :-)</p>
<p>Another useful option is the &quot;verbose&quot; (&quot;-v&quot;) option to &quot;prove&quot;. It prints the name of each test case as it is being run:</p>

<pre>    $ CATALYST_DEBUG=0 prove -vwl t
</pre> <h2>RUNNING A SINGLE TEST</h2>
<p>You can also run a single script by appending its name to the &quot;prove&quot; command. For example:</p>

<pre>    $ CATALYST_DEBUG=0 prove -wl t/01app.t
</pre>
<p>Also note that you can also run tests directly from Perl without &quot;prove&quot;. For example:</p>

<pre>    $ CATALYST_DEBUG=0 perl -w -Ilib t/01app.t
</pre> <h2>ADDING YOUR OWN TEST SCRIPT</h2>
<p>Although the Catalyst helper scripts provide a basic level of checks &quot;for free,&quot; testing can become significantly more helpful when you write your own tests to exercise the various parts of your application. The Test::WWW::Mechanize::Catalyst module is very popular for writing these sorts of test cases. This module extends Test::WWW::Mechanize (and therefore WWW::Mechanize) to allow you to automate the action of a user &quot;clicking around&quot; inside your application. It gives you all the benefits of testing on a live system without the messiness of having to use an actual web server, and a real person to do the clicking.</p>
<p>To create a sample test case, open the <i>t/live_app01.t</i> file in your editor and enter the following:</p>

<pre>    #!/usr/bin/env perl
    use strict;
    use warnings;
    use Test::More;
    # Need to specify the name of your app as arg on next line
    # Can also do:
    #   use Test::WWW::Mechanize::Catalyst &quot;MyApp&quot;;
    BEGIN { use_ok(&quot;Test::WWW::Mechanize::Catalyst&quot; =&gt; &quot;MyApp&quot;) }
    # Create two 'user agents' to simulate two different users ('test01' &amp; 'test02')
    my $ua1 = Test::WWW::Mechanize::Catalyst-&gt;new;
    my $ua2 = Test::WWW::Mechanize::Catalyst-&gt;new;
    # Use a simplified for loop to do tests that are common to both users
    # Use get_ok() to make sure we can hit the base URL
    # Second arg = optional description of test (will be displayed for failed tests)
    # Note that in test scripts you send everything to 'http://localhost'
    $_-&gt;get_ok(&quot;http://localhost/&quot;, &quot;Check redirect of base URL&quot;) for $ua1, $ua2;
    # Use title_is() to check the contents of the &lt;title&gt;...&lt;/title&gt; tags
    $_-&gt;title_is(&quot;Login&quot;, &quot;Check for login title&quot;) for $ua1, $ua2;
    # Use content_contains() to match on text in the html body
    $_-&gt;content_contains(&quot;You need to log in to use this application&quot;,
        &quot;Check we are NOT logged in&quot;) for $ua1, $ua2;
    # Log in as each user
    # Specify username and password on the URL
    $ua1-&gt;get_ok(&quot;http://localhost/login?username=test01&amp;password=mypass&quot;, &quot;Login 'test01'&quot;);
    # Could make user2 like user1 above, but use the form to show another way
    $ua2-&gt;submit_form(
        fields =&gt; {
            username =&gt; 'test02',
            password =&gt; 'mypass',
        });
    # Go back to the login page and it should show that we are already logged in
    $_-&gt;get_ok(&quot;http://localhost/login&quot;, &quot;Return to '/login'&quot;) for $ua1, $ua2;
    $_-&gt;title_is(&quot;Login&quot;, &quot;Check for login page&quot;) for $ua1, $ua2;
    $_-&gt;content_contains(&quot;Please Note: You are already logged in as &quot;,
        &quot;Check we ARE logged in&quot; ) for $ua1, $ua2;
    # 'Click' the 'Logout' link (see also 'text_regex' and 'url_regex' options)
    $_-&gt;follow_link_ok({n =&gt; 4}, &quot;Logout via first link on page&quot;) for $ua1, $ua2;
    $_-&gt;title_is(&quot;Login&quot;, &quot;Check for login title&quot;) for $ua1, $ua2;
    $_-&gt;content_contains(&quot;You need to log in to use this application&quot;,
        &quot;Check we are NOT logged in&quot;) for $ua1, $ua2;
    # Log back in
    $ua1-&gt;get_ok(&quot;http://localhost/login?username=test01&amp;password=mypass&quot;,
        &quot;Login 'test01'&quot;);
    $ua2-&gt;get_ok(&quot;http://localhost/login?username=test02&amp;password=mypass&quot;,
        &quot;Login 'test02'&quot;);
    # Should be at the Book List page... do some checks to confirm
    $_-&gt;title_is(&quot;Book List&quot;, &quot;Check for book list title&quot;) for $ua1, $ua2;
    $ua1-&gt;get_ok(&quot;http://localhost/books/list&quot;, &quot;'test01' book list&quot;);
    $ua1-&gt;get_ok(&quot;http://localhost/login&quot;, &quot;Login Page&quot;);
    $ua1-&gt;get_ok(&quot;http://localhost/books/list&quot;, &quot;'test01' book list&quot;);
    $_-&gt;content_contains(&quot;Book List&quot;, &quot;Check for book list title&quot;) for $ua1, $ua2;
    # Make sure the appropriate logout buttons are displayed
    $_-&gt;content_contains(&quot;/logout\&quot;&gt;User Logout&lt;/a&gt;&quot;,
        &quot;Both users should have a 'User Logout'&quot;) for $ua1, $ua2;
    $ua1-&gt;content_contains(&quot;/books/form_create\&quot;&gt;Admin Create&lt;/a&gt;&quot;,
        &quot;'test01' should have a create link&quot;);
    $ua2-&gt;content_lacks(&quot;/books/form_create\&quot;&gt;Admin Create&lt;/a&gt;&quot;,
        &quot;'test02' should NOT have a create link&quot;);
    $ua1-&gt;get_ok(&quot;http://localhost/books/list&quot;, &quot;View book list as 'test01'&quot;);
    # User 'test01' should be able to create a book with the &quot;formless create&quot; URL
    $ua1-&gt;get_ok(&quot;http://localhost/books/url_create/TestTitle/2/4&quot;,
        &quot;'test01' formless create&quot;);
    $ua1-&gt;title_is(&quot;Book Created&quot;, &quot;Book created title&quot;);
    $ua1-&gt;content_contains(&quot;Added book 'TestTitle'&quot;, &quot;Check title added OK&quot;);
    $ua1-&gt;content_contains(&quot;by 'Stevens'&quot;, &quot;Check author added OK&quot;);
    $ua1-&gt;content_contains(&quot;with a rating of 2.&quot;, &quot;Check rating added&quot;);
    # Try a regular expression to combine the previous 3 checks &amp; account for whitespace
    $ua1-&gt;content_like(qr/Added book 'TestTitle'\s+by 'Stevens'\s+with a rating of 2./,
        &quot;Regex check&quot;);
    # Make sure the new book shows in the list
    $ua1-&gt;get_ok(&quot;http://localhost/books/list&quot;, &quot;'test01' book list&quot;);
    $ua1-&gt;title_is(&quot;Book List&quot;, &quot;Check logged in and at book list&quot;);
    $ua1-&gt;content_contains(&quot;Book List&quot;, &quot;Book List page test&quot;);
    $ua1-&gt;content_contains(&quot;TestTitle&quot;, &quot;Look for 'TestTitle'&quot;);
    # Make sure the new book can be deleted
    # Get all the Delete links on the list page
    my @delLinks = $ua1-&gt;find_all_links(text =&gt; 'Delete');
    # Use the final link to delete the last book
    $ua1-&gt;get_ok($delLinks[$#delLinks]-&gt;url, 'Delete last book');
    # Check that delete worked
    $ua1-&gt;content_contains(&quot;Book List&quot;, &quot;Book List page test&quot;);
    $ua1-&gt;content_like(qr/Deleted book \d+/, &quot;Deleted book #&quot;);
    # User 'test02' should not be able to add a book
    $ua2-&gt;get_ok(&quot;http://localhost/books/url_create/TestTitle2/2/5&quot;, &quot;'test02' add&quot;);
    $ua2-&gt;content_contains(&quot;Unauthorized!&quot;, &quot;Check 'test02' cannot add&quot;);
    done_testing;
</pre>
<p>The <i>live_app.t</i> test cases uses copious comments to explain each step of the process. In addition to the techniques shown here, there are a variety of other methods available in Test::WWW::Mechanize::Catalyst (for example, regex-based matching). Consult Test::WWW::Mechanize::Catalyst, Test::WWW::Mechanize, WWW::Mechanize, and Test::More for more detail.</p>
<p><b>TIP</b>: For <i>unit tests</i> vs. the &quot;full application tests&quot; approach used by Test::WWW::Mechanize::Catalyst, see Catalyst::Test.</p>
<p><b>Note:</b> The test script does not test the &quot;form_create&quot; and &quot;form_create_do&quot; actions. That is left as an exercise for the reader (you should be able to complete that logic using the existing code as a template).</p>
<p>To run the new test script, use a command such as:</p>

<pre>    $ CATALYST_DEBUG=0 prove -vwl t/live_app01.t
</pre>
<p>or</p>

<pre>    $ DBIC_TRACE=0 CATALYST_DEBUG=0 prove -vwl t/live_app01.t
</pre>
<p>Experiment with the &quot;DBIC_TRACE&quot;, &quot;CATALYST_DEBUG&quot; and &quot;-v&quot; settings. If you find that there are errors, use the techniques discussed in the &quot;Catalyst Debugging&quot; section (Chapter 7) to isolate and fix any problems.</p>
<p>If you want to run the test case under the Perl interactive debugger, try a command such as:</p>

<pre>    $ DBIC_TRACE=0 CATALYST_DEBUG=0 perl -d -Ilib t/live_app01.t
</pre>
<p>Note that although this tutorial uses a single custom test case for simplicity, you may wish to break your tests into different files for better organization.</p>
<p><b>TIP:</b> If you have a test case that fails, you will receive an error similar to the following:</p>

<pre>    #   Failed test 'Check we are NOT logged in'
    #   in t/live_app01.t at line 31.
    #     searched: &quot;\x{0a}&lt;!DOCTYPE HTML PUBLIC &quot;-//W3C//DTD HTML 4.01 Tran&quot;...
    #   can't find: &quot;You need to log in to use this application.&quot;
</pre>
<p>Unfortunately, this only shows us the first 50 characters of the HTML returned by the request -- not enough to determine where the problem lies. A simple technique that can be used in such situations is to temporarily insert a line similar to the following right after the failed test:</p>

<pre>    diag $ua1-&gt;content;
</pre>
<p>This will cause the full HTML returned by the request to be displayed.</p>
<p>Another approach to see the full HTML content at the failure point in a series of tests would be to insert a &quot;&quot;$DB::single=1;&quot; right above the location of the failure and run the test under the Perl debugger (with &quot;-d&quot;) as shown above. Then you can use the debugger to explore the state of the application right before or after the failure.</p> <h2>SUPPORTING BOTH PRODUCTION AND TEST DATABASES</h2>
<p>You may wish to leverage the techniques discussed in this tutorial to maintain both a &quot;production database&quot; for your live application and a &quot;testing database&quot; for your test cases. One advantage to Test::WWW::Mechanize::Catalyst is that it runs your full application; however, this can complicate things when you want to support multiple databases.</p> <h3>DATABASE CONFIG SWITCHING IN YOUR MODEL CLASS</h3>
<p>One solution is to allow the database specification to be overridden with an environment variable. For example, open <i>lib/MyApp/Model/DB.pm</i> in your editor and change the &quot;__PACKAGE__-&gt;config(...&quot; declaration to resemble:</p>

<pre>    my $dsn = $ENV{MYAPP_DSN} ||= 'dbi:SQLite:myapp.db';
    __PACKAGE__-&gt;config(
        schema_class =&gt; 'MyApp::Schema',
        connect_info =&gt; {
            dsn =&gt; $dsn,
            user =&gt; '',
            password =&gt; '',
            on_connect_do =&gt; q{PRAGMA foreign_keys = ON},
        }
    );
</pre>
<p>Then, when you run your test case, you can use commands such as:</p>

<pre>    $ cp myapp.db myappTEST.db
    $ CATALYST_DEBUG=0 MYAPP_DSN=&quot;dbi:SQLite:myappTEST.db&quot; prove -vwl t/live_app01.t
</pre>
<p>This will modify the DSN only while the test case is running. If you launch your normal application without the &quot;MYAPP_DSN&quot; environment variable defined, it will default to the same &quot;dbi:SQLite:myapp.db&quot; as before.</p> <h3>DATABASE CONFIG SWITCHING USING MULTIPLE CONFIG FILES</h3>
<p>Catalyst::Plugin::ConfigLoader has functionality to load multiple config files based on environment variables, allowing you to override your default (production) database connection settings during development (or vice versa).</p>
<p>Setting $ENV{ MYAPP_CONFIG_LOCAL_SUFFIX } to 'testing' in your test script results in loading of an additional config file named <i>myapp_testing.conf</i> after <i>myapp.conf</i> which will override any parameters in <i>myapp.conf</i>.</p>
<p>You should set the environment variable in the BEGIN block of your test script to make sure it's set before your Catalyst application is started.</p>
<p>The following is an example for a config and test script for a DBIx::Class model named MyDB and a controller named Foo:</p>
<p>myapp_testing.conf:</p>

<pre>    &lt;Model::MyDB&gt;
        &lt;connect_info&gt;
            dsn dbi:SQLite:myapp.db
        &lt;/connect_info&gt;
    &lt;/Model::MyDB&gt;
</pre>
<p>t/controller_Foo.t:</p>

<pre>    use strict;
    use warnings;
    use Test::More;
    BEGIN {
        $ENV{ MYAPP_CONFIG_LOCAL_SUFFIX } = 'testing';
    }
    eval &quot;use Test::WWW::Mechanize::Catalyst 'MyApp'&quot;;
    plan $@
        ? ( skip_all =&gt; 'Test::WWW::Mechanize::Catalyst required' )
        : ( tests =&gt; 2 );
    ok( my $mech = Test::WWW::Mechanize::Catalyst-&gt;new, 'Created mech object' );
    $mech-&gt;get_ok( 'http://localhost/foo' );
</pre>
<p>You can jump to the next chapter of the tutorial here: Advanced CRUD</p> <h2>AUTHOR</h2>
<p>Kennedy Clark, &quot;hkclark@gmail.com&quot;</p>
<p>Feel free to contact the author for any errors or suggestions, but the best way to report issues is via the CPAN RT Bug system at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Manual&gt;.</p>
<p>Copyright 2006-2011, Kennedy Clark, under the Creative Commons Attribution Share-Alike License Version 3.0 (&lt;https://creativecommons.org/licenses/by-sa/3.0/us/&gt;).</p>
