---
title: "Catalyst::Manual::Tutorial::07_Debugging(3)"
name: "catalyst-manual-tutorial-07_debugging"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-tutorial-07_debugging/"
description: "Catalyst::Manual::Tutorial::07_Debugging – Catalyst Tutorial - Chapter 7: Debugging"
---

<p>Catalyst::Manual::Tutorial::07_Debugging – Catalyst Tutorial - Chapter 7: Debugging</p> <h2>OVERVIEW</h2>
<p>This is <b>Chapter 7 of 10</b> for the Catalyst tutorial.</p>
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
<dd><b>07_Debugging</b></dd> 
<dt>8.</dt> 
<dd>Testing</dd> 
<dt>9.</dt> 
<dd>Advanced CRUD</dd> 
<dt>10.</dt> 
<dd>Appendices</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This chapter of the tutorial takes a brief look at the primary options available for troubleshooting Catalyst applications.</p>
<p>Source code for the tutorial in included in the <i>/home/catalyst/Final</i> directory of the Tutorial Virtual machine (one subdirectory per chapter). There are also instructions for downloading the code in Catalyst::Manual::Tutorial::01_Intro.</p>
<p>Note that when it comes to debugging and troubleshooting, there are two camps:</p>
<ul> <li>Fans of &quot;log&quot; and &quot;print&quot; statements embedded in the code.</li> <li>Fans of interactive debuggers.</li>
</ul>
<p>Catalyst is able to easily accommodate both styles of debugging.</p> <h2>LOG STATEMENTS</h2>
<p>Folks in the former group can use Catalyst's &quot;$c-&gt;log&quot; facility. (See Catalyst::Log for more detail.) For example, if you add the following code to a controller action method:</p>

<pre>    $c-&gt;log-&gt;info(&quot;Starting the foreach loop here&quot;);
    $c-&gt;log-&gt;debug(&quot;Value of \$id is: &quot;.$id);
</pre>
<p>Then the Catalyst development server will display your message along with the other debug output. To accomplish the same thing in a TT template view use:</p>

<pre>    [% c.log.debug(&quot;This is a test log message&quot;) %]
</pre>
<p>As with many other logging facilities, a method is defined for each of the following &quot;logging levels&quot; (in increasing order of severity/importance):</p>

<pre>    $c-&gt;log-&gt;debug
    $c-&gt;log-&gt;info
    $c-&gt;log-&gt;warn
    $c-&gt;log-&gt;error
    $c-&gt;log-&gt;fatal
</pre>
<p>You can also use Data::Dumper in both Catalyst code and in TT templates. For use in Catalyst code:</p>

<pre> use Data::Dumper;
 $c-&gt;log-&gt;debug(&quot;\$var is: &quot;.Dumper($c-&gt;stash-&gt;{something}));
</pre>
<p>and TT templates:</p>

<pre> [% USE Dumper ; Dumper.dump(c.stash.something) %].
</pre>
<p><b>NOTE:</b> Whether you are a logging fanatic or not, we strongly recommend that you take advantage of Log::Log4perl or Log::Dispatch. It's easy to use Catalyst::Log with either of these and they will provide a huge amount of extra functionality that you will want in virtually every production application you run or support.</p> <h2>RUNNING CATALYST UNDER THE PERL DEBUGGER</h2>
<p>Members of the interactive-debugger fan club will also be at home with Catalyst applications. One approach to this style of Perl debugging is to embed breakpoints in your code. For example, open &quot;lib/MyApp/Controller/Books.pm&quot; in your editor and add the &quot;DB::single=1&quot; line as follows inside the &quot;list&quot; method (I like to &quot;left-justify&quot; my debug statements so I don't forget to remove them, but you can obviously indent them if you prefer):</p>

<pre>    sub list :Local {
        # Retrieve the usual Perl OO '$self' for this object. $c is the Catalyst
        # 'Context' that's used to 'glue together' the various components
        # that make up the application
        my ($self, $c) = @_;
    $DB::single=1;
        # Retrieve all of the book records as book model objects and store in the
        # stash where they can be accessed by the TT template
        $c-&gt;stash-&gt;{books} = [$c-&gt;model('DB::Book')-&gt;all];
        # Set the TT template to use.  You will almost always want to do this
        # in your action methods.
        $c-&gt;stash-&gt;{template} = 'books/list.tt2';
    }
</pre>
<p>This causes the Perl Debugger to enter &quot;single step mode&quot; when this command is encountered (it has no effect when Perl is run without the &quot;-d&quot; flag).</p>
<p><b>NOTE:</b> The &quot;DB&quot; here is the Perl Debugger, not the DB model.</p>
<p>If you haven't done it already, enable SQL logging as before:</p>

<pre>    $ export DBIC_TRACE=1
</pre>
<p>To now run the Catalyst development server under the Perl debugger, simply prepend &quot;perl -d&quot; to the front of &quot;script/myapp_server.pl&quot;:</p>

<pre>    $ perl -d script/myapp_server.pl
</pre>
<p>This will start the interactive debugger and produce output similar to:</p>

<pre>    $ perl -d script/myapp_server.pl
    Loading DB routines from perl5db.pl version 1.3
    Editor support available.
    Enter h or `h h' for help, or `man perldebug' for more help.
    main::(script/myapp_server.pl:16):      my $debug         = 0;
      DB&lt;1&gt;
</pre>
<p>Press the &quot;c&quot; key and hit &quot;Enter&quot; to continue executing the Catalyst development server under the debugger. Although execution speed will be slightly slower than normal, you should soon see the usual Catalyst startup debug information.</p>
<p>Now point your browser to &lt;http://localhost:3000/books/list&gt; and log in. Once the breakpoint is encountered in the &quot;MyApp::Controller::list&quot; method, the console session running the development server will drop to the Perl debugger prompt:</p>

<pre>    MyApp::Controller::Books::list(/home/catalyst/MyApp/script/../lib/MyApp/Controller/Books.pm:48):
    48:         $c-&gt;stash-&gt;{books} = [$c-&gt;model('DB::Book')-&gt;all];
      DB&lt;1&gt;
</pre>
<p>You now have the full Perl debugger at your disposal. First use the &quot;next&quot; feature by typing &quot;n&quot; to execute the &quot;all&quot; method on the Book model (&quot;n&quot; jumps over method/subroutine calls; you can also use &quot;s&quot; to &quot;single-step&quot; into methods/subroutines):</p>

<pre>      DB&lt;1&gt; n
    SELECT me.id, me.title, me.rating, me.created, me.updated FROM book me:
    MyApp::Controller::Books::list(/home/catalyst/MyApp/script/../lib/MyApp/Controller/Books.pm:53):
    53:         $c-&gt;stash-&gt;{template} = 'books/list.tt2';
      DB&lt;1&gt;
</pre>
<p>This takes you to the next line of code where the template name is set. Notice that because we enabled &quot;DBIC_TRACE=1&quot; earlier, SQL debug output also shows up in the development server debug information.</p>
<p>Next, list the methods available on our &quot;Book&quot; model:</p>

<pre>      DB&lt;1&gt; m $c-&gt;model('DB::Book')
    ()
    (0+
    (bool
    __result_class_accessor
    __source_handle_accessor
    _add_alias
    __bool
    _build_unique_query
    _calculate_score
    _collapse_cond
    &lt;lines removed for brevity&gt;
      DB&lt;2&gt;
</pre>
<p>We can also play with the model directly:</p>

<pre>      DB&lt;2&gt; x ($c-&gt;model('DB::Book')-&gt;all)[1]-&gt;title
    SELECT me.id, me.title, me.rating, me.created, me.updated FROM book me:
    0  'TCP/IP Illustrated, Volume 1'
</pre>
<p>This uses the Perl debugger &quot;x&quot; command to display the title of a book.</p>
<p>Next we inspect the &quot;books&quot; element of the Catalyst &quot;stash&quot; (the 4 argument to the &quot;x&quot; command limits the depth of the dump to 4 levels):</p>

<pre>      DB&lt;3&gt; x 4 $c-&gt;stash-&gt;{books}
    0  ARRAY(0xa8f3b7c)
       0  MyApp::Model::DB::Book=HASH(0xb8e702c)
          '_column_data' =&gt; HASH(0xb8e5e2c)
             'created' =&gt; '2009-05-08 10:19:46'
             'id' =&gt; 1
             'rating' =&gt; 5
             'title' =&gt; 'CCSP SNRS Exam Certification Guide'
             'updated' =&gt; '2009-05-08 10:19:46'
          '_in_storage' =&gt; 1
    &lt;lines removed for brevity&gt;
</pre>
<p>Then enter the &quot;c&quot; command to continue processing until the next breakpoint is hit (or the application exits):</p>

<pre>      DB&lt;4&gt; c
    SELECT author.id, author.first_name, author.last_name FROM ...
</pre>
<p>Finally, press &quot;Ctrl+C&quot; to break out of the development server. Because we are running inside the Perl debugger, you will drop to the debugger prompt.</p>

<pre>    ^CCatalyst::Engine::HTTP::run(/usr/local/share/perl/5.10.0/Catalyst/Engine/HTTP.pm:260):
    260:            while ( accept( Remote, $daemon ) ) {
    DB&lt;4&gt;
</pre>
<p>Finally, press &quot;q&quot; to exit the debugger and return to your OS shell prompt:</p>

<pre>      DB&lt;4&gt; q
    $
</pre>
<p>For more information on using the Perl debugger, please see &quot;perldebug&quot; and &quot;perldebtut&quot;. For those daring souls out there, you can dive down even deeper into the magical depths of this fine debugger by checking out &quot;perldebguts&quot;.</p>
<p>You can also type &quot;h&quot; or &quot;h h&quot; at the debugger prompt to view the built-in help screens.</p>
<p>For an excellent book covering all aspects of the Perl debugger, we highly recommend reading 'Pro Perl Debugging' by Richard Foley.</p>
<p>Oh yeah, before you forget, be sure to remove the &quot;DB::single=1&quot; line you added above in &quot;lib/MyApp/Controller/Books.pm&quot;.</p> <h2>DEBUGGING MODULES FROM CPAN</h2>
<p>Although the techniques discussed above work well for code you are writing, what if you want to use print/log/warn messages or set breakpoints in code that you have installed from CPAN (or in module that ship with Perl)? One helpful approach is to place a copy of the module inside the &quot;lib&quot; directory of your Catalyst project. When Catalyst loads, it will load from inside your &quot;lib&quot; directory first, only turning to the global modules if a local copy cannot be found. You can then make modifications such as adding a &quot;$DB::single=1&quot; to the local copy of the module without risking the copy in the original location. This can also be a great way to &quot;locally override&quot; bugs in modules while you wait for a fix on CPAN.</p>
<p>Matt Trout has suggested the following shortcut to create a local copy of an installed module:</p>

<pre>    mkdir -p lib/Module; cp `perldoc -l Module::Name` lib/Module/
</pre>
<p>Note: If you are following along in Debian 6 or Ubuntu, you will need to install the &quot;perl-doc&quot; package to use the &quot;perldoc&quot; command. Use &quot;sudo aptitude install perl-doc&quot; to do that.</p>
<p>For example, you could make a copy of Catalyst::Plugin::Authentication with the following command:</p>

<pre>    mkdir -p lib/Catalyst/Plugin; cp \
        `perldoc -l Catalyst::Plugin::Authentication` lib/Catalyst/Plugin
</pre>
<p>You can then use the local copy inside your project to place logging messages and/or breakpoints for further study of that module.</p>
<p><b>Note:</b> Matt has also suggested the following tips for Perl debugging:</p>
<ul> <li>Check the version of an installed module:  <pre>    perl -M&lt;mod_name&gt; -e 'print &quot;$&lt;mod_name&gt;::VERSION\n&quot;'
    </pre> <p>For example:</p>  <pre>    $ perl -MCatalyst::Plugin::Authentication -e \
        'print $Catalyst::Plugin::Authentication::VERSION;'
    0.07
    </pre> <p>and if you are using bash aliases:</p>  <pre>    alias pmver=&quot;perl -le '\$m = shift; eval qq(require \$m) \
        or die qq(module \&quot;\$m\&quot; is not installed\\n); \
        print \$m-&gt;VERSION'&quot;
    </pre> </li> <li>Check if a modules contains a given method:  <pre>    perl -MModule::Name -e 'print Module::Name-&gt;can(&quot;method&quot;);'
    </pre> <p>For example:</p>  <pre>    $ perl -MCatalyst::Plugin::Authentication -e \
        'print Catalyst::Plugin::Authentication-&gt;can(&quot;user&quot;);'
    CODE(0x9c8db2c)
    </pre> <p>If the method exists, the Perl &quot;can&quot; method returns a coderef. Otherwise, it returns undef and nothing will be printed.</p> </li>
</ul> <h2>TT DEBUGGING</h2>
<p>If you run into issues during the rendering of your template, it might be helpful to enable TT &quot;DEBUG&quot; options. You can do this in a Catalyst environment by adding a &quot;DEBUG&quot; line to the &quot;__PACKAGE__-&quot;config&gt; declaration in &quot;lib/MyApp/View/HTML.pm&quot;:</p>

<pre>    __PACKAGE__-&gt;config({
        TEMPLATE_EXTENSION =&gt; '.tt2',
        DEBUG              =&gt; 'undef',
    });
</pre>
<p>There are a variety of options you can use, such as 'undef', 'all', 'service', 'context', 'parser' and 'provider'. See Template::Constants for more information (remove the &quot;DEBUG_&quot; portion of the name shown in the TT docs and convert to lower case for use inside Catalyst).</p>
<p><b>NOTE:</b> <b>Please be sure to disable TT debug options before continuing</b> <b>with the tutorial</b> (especially the 'undef' option -- leaving this enabled will conflict with several of the conventions used by this tutorial to leave some variables undefined on purpose).</p>
<p>Happy debugging.</p>
<p>You can jump to the next chapter of the tutorial here: Testing</p> <h2>AUTHOR</h2>
<p>Kennedy Clark, &quot;hkclark@gmail.com&quot;</p>
<p>Feel free to contact the author for any errors or suggestions, but the best way to report issues is via the CPAN RT Bug system at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Manual&gt;.</p>
<p>Copyright 2006-2011, Kennedy Clark, under the Creative Commons Attribution Share-Alike License Version 3.0 (&lt;https://creativecommons.org/licenses/by-sa/3.0/us/&gt;).</p>
