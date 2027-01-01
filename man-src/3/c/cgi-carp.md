---
title: "CGI::Carp(3)"
name: "cgi-carp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-carp/"
description: "CGI::Carp – CGI routines for writing to the HTTPD (or other) error log"
---

<p>CGI::Carp – CGI routines for writing to the HTTPD (or other) error log</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Carp;
    croak "We're outta here!";
    confess "It was my fault: $!";
    carp "It was your fault!";   
    warn "I'm confused";
    die  "I'm dying.\n";
    use CGI::Carp qw(cluck);
    cluck "I wouldn't do that if I were you";
    use CGI::Carp qw(fatalsToBrowser);
    die "Fatal error messages are now sent to browser";</code></pre><h2>DESCRIPTION</h2>
<p>CGI scripts have a nasty habit of leaving warning messages in the error logs that are neither time stamped nor fully identified. Tracking down the script that caused the error is a pain. This fixes that. Replace the usual</p>

<pre>    use Carp;
</pre>
<p>with</p>

<pre>    use CGI::Carp
</pre>
<p>The standard <b>warn()</b>, die (), <b>croak()</b>, <b>confess()</b> and <b>carp()</b> calls will be replaced with functions that write time-stamped messages to the HTTP server error log.</p>
<p>For example:</p>

<pre>   [Fri Nov 17 21:40:43 1995] test.pl: I'm confused at test.pl line 3.
   [Fri Nov 17 21:40:43 1995] test.pl: Got an error message: Permission denied.
   [Fri Nov 17 21:40:43 1995] test.pl: I'm dying.
</pre> <h2>REDIRECTING ERROR MESSAGES</h2>
<p>By default, error messages are sent to STDERR. Most HTTPD servers direct STDERR to the server's error log. Some applications may wish to keep private error logs, distinct from the server's error log, or they may wish to direct error messages to STDOUT so that the browser will receive them.</p>
<p>The carpout() function is provided for this purpose. Since <b>carpout()</b> is not exported by default, you must import it explicitly by saying</p>

<pre>   use CGI::Carp qw(carpout);
</pre>
<p>The <b>carpout()</b> function requires one argument, a reference to an open filehandle for writing errors. It should be called in a &quot;BEGIN&quot; block at the top of the CGI application so that compiler errors will be caught. Example:</p>

<pre>   BEGIN {
     use CGI::Carp qw(carpout);
     open(LOG, &quot;&gt;&gt;/usr/local/cgi-logs/mycgi-log&quot;) or
       die(&quot;Unable to open mycgi-log: $!\n&quot;);
     carpout(LOG);
   }
</pre>
<p><b>carpout()</b> does not handle file locking on the log for you at this point. Also, note that <b>carpout()</b> does not work with in-memory file handles, although a patch would be welcome to address that.</p>
<p>The real STDERR is not closed -- it is moved to CGI::Carp::SAVEERR. Some servers, when dealing with CGI scripts, close their connection to the browser when the script closes STDOUT and STDERR. CGI::Carp::SAVEERR is there to prevent this from happening prematurely.</p>
<p>You can pass filehandles to <b>carpout()</b> in a variety of ways. The &quot;correct&quot; way according to Tom Christiansen is to pass a reference to a filehandle GLOB:</p>

<pre>    carpout(\*LOG);
</pre>
<p>This looks weird to mere mortals however, so the following syntaxes are accepted as well:</p>

<pre>    carpout(LOG);
    carpout(main::LOG);
    carpout(main'LOG);
    carpout(\LOG);
    carpout(\'main::LOG');
    ... and so on
</pre>
<p>FileHandle and other objects work as well.</p>
<p>Use of <b>carpout()</b> is not great for performance, so it is recommended for debugging purposes or for moderate-use applications. A future version of this module may delay redirecting STDERR until one of the CGI::Carp methods is called to prevent the performance hit.</p> <h2>MAKING PERL ERRORS APPEAR IN THE BROWSER WINDOW</h2>
<p>If you want to send fatal (die, confess) errors to the browser, import the special &quot;fatalsToBrowser&quot; subroutine:</p>

<pre>    use CGI::Carp qw(fatalsToBrowser);
    die &quot;Bad error here&quot;;
</pre>
<p>Fatal errors will now be echoed to the browser as well as to the log. CGI::Carp arranges to send a minimal HTTP header to the browser so that even errors that occur in the early compile phase will be seen. Nonfatal errors will still be directed to the log file only (unless redirected with carpout).</p>
<p>Note that fatalsToBrowser may <b>not</b> work well with mod_perl version 2.0 and higher.</p> <h3>Changing the default message</h3>
<p>By default, the software error message is followed by a note to contact the Webmaster by e-mail with the time and date of the error. If this message is not to your liking, you can change it using the <b>set_message()</b> routine. This is not imported by default; you should import it on the <b>use()</b> line:</p>

<pre>    use CGI::Carp qw(fatalsToBrowser set_message);
    set_message(&quot;It's not a bug, it's a feature!&quot;);
</pre>
<p>You may also pass in a code reference in order to create a custom error message. At run time, your code will be called with the text of the error message that caused the script to die. Example:</p>

<pre>    use CGI::Carp qw(fatalsToBrowser set_message);
    BEGIN {
       sub handle_errors {
          my $msg = shift;
          print &quot;&lt;h1&gt;Oh gosh&lt;/h1&gt;&quot;;
          print &quot;&lt;p&gt;Got an error: $msg&lt;/p&gt;&quot;;
      }
      set_message(\&amp;handle_errors);
    }
</pre>
<p>In order to correctly intercept compile-time errors, you should call <b>set_message()</b> from within a BEGIN{} block.</p> <h2>DOING MORE THAN PRINTING A MESSAGE IN THE EVENT OF PERL ERRORS</h2>
<p>If fatalsToBrowser in conjunction with set_message does not provide you with all of the functionality you need, you can go one step further by specifying a function to be executed any time a script calls &quot;die&quot;, has a syntax error, or dies unexpectedly at runtime with a line like &quot;undef-&gt;<b>explode()</b>;&quot;.</p>

<pre>    use CGI::Carp qw(set_die_handler);
    BEGIN {
       sub handle_errors {
          my $msg = shift;
          print &quot;content-type: text/html\n\n&quot;;
          print &quot;&lt;h1&gt;Oh gosh&lt;/h1&gt;&quot;;
          print &quot;&lt;p&gt;Got an error: $msg&lt;/p&gt;&quot;;
          #proceed to send an email to a system administrator,
          #write a detailed message to the browser and/or a log,
          #etc....
      }
      set_die_handler(\&amp;handle_errors);
    }
</pre>
<p>Notice that if you use <b>set_die_handler()</b>, you must handle sending HTML headers to the browser yourself if you are printing a message.</p>
<p>If you use <b>set_die_handler()</b>, you will most likely interfere with the behavior of fatalsToBrowser, so you must use this or that, not both.</p>
<p>Using <b>set_die_handler()</b> sets SIG{__DIE__} (as does fatalsToBrowser), and there is only one SIG{__DIE__}. This means that if you are attempting to set SIG{__DIE__} yourself, you may interfere with this module's functionality, or this module may interfere with your module's functionality.</p> <h2>SUPPRESSING PERL ERRORS APPEARING IN THE BROWSER WINDOW</h2>
<p>A problem sometimes encountered when using fatalsToBrowser is when a die() is done inside an &quot;eval&quot; body or expression. Even though the fatalsToBrower support takes precautions to avoid this, you still may get the error message printed to STDOUT. This may have some undesirable effects when the purpose of doing the eval is to determine which of several algorithms is to be used.</p>
<p>By setting $CGI::Carp::TO_BROWSER to 0 you can suppress printing the &quot;die&quot; messages but without all of the complexity of using &quot;set_die_handler&quot;. You can localize this effect to inside &quot;eval&quot; bodies if this is desirable: For example:</p>

<pre> eval {
   local $CGI::Carp::TO_BROWSER = 0;
   die &quot;Fatal error messages not sent browser&quot;
 }
 # $@ will contain error message
</pre> <h2>MAKING WARNINGS APPEAR AS HTML COMMENTS</h2>
<p>It is also possible to make non-fatal errors appear as HTML comments embedded in the output of your program. To enable this feature, export the new &quot;warningsToBrowser&quot; subroutine. Since sending warnings to the browser before the HTTP headers have been sent would cause an error, any warnings are stored in an internal buffer until you call the <b>warningsToBrowser()</b> subroutine with a true argument:</p>

<pre>    use CGI::Carp qw(fatalsToBrowser warningsToBrowser);
    use CGI qw(:standard);
    print header();
    warningsToBrowser(1);
</pre>
<p>You may also give a false argument to <b>warningsToBrowser()</b> to prevent warnings from being sent to the browser while you are printing some content where HTML comments are not allowed:</p>

<pre>    warningsToBrowser(0);    # disable warnings
    print &quot;&lt;script type=\&quot;text/javascript\&quot;&gt;&lt;!--\n&quot;;
    print_some_javascript_code();
    print &quot;//--&gt;&lt;/script&gt;\n&quot;;
    warningsToBrowser(1);    # re-enable warnings
</pre>
<p>Note: In this respect <b>warningsToBrowser()</b> differs fundamentally from <b>fatalsToBrowser()</b>, which you should never call yourself!</p> <h2>OVERRIDING THE NAME OF THE PROGRAM</h2>
<p>CGI::Carp includes the name of the program that generated the error or warning in the messages written to the log and the browser window. Sometimes, Perl can get confused about what the actual name of the executed program was. In these cases, you can override the program name that CGI::Carp will use for all messages.</p>
<p>The quick way to do that is to tell CGI::Carp the name of the program in its use statement. You can do that by adding &quot;name=cgi_carp_log_name&quot; to your &quot;use&quot; statement. For example:</p>

<pre>    use CGI::Carp qw(name=cgi_carp_log_name);
</pre>
<p>. If you want to change the program name partway through the program, you can use the set_progname() function instead. It is not exported by default, you must import it explicitly by saying</p>

<pre>    use CGI::Carp qw(set_progname);
</pre>
<p>Once you've done that, you can change the logged name of the program at any time by calling</p>

<pre>    set_progname(new_program_name);
</pre>
<p>You can set the program back to the default by calling</p>

<pre>    set_progname(undef);
</pre>
<p>Note that this override doesn't happen until after the program has compiled, so any compile-time errors will still show up with the non-overridden program name</p> <h2>TURNING OFF TIMESTAMPS IN MESSAGES</h2>
<p>If your web server automatically adds a timestamp to each log line, you may not need CGI::Carp to add its own. You can disable timestamping by importing &quot;noTimestamp&quot;:</p>

<pre>    use CGI::Carp qw(noTimestamp);
</pre>
<p>Alternatively you can set $CGI::Carp::NO_TIMESTAMP to 1.</p>
<p>Note that the name of the program is still automatically included in the message.</p> <h2>GETTING THE FULL PATH OF THE SCRIPT IN MESSAGES</h2>
<p>Set $CGI::Carp::FULL_PATH to 1.</p> <h2>AUTHOR INFORMATION</h2>
<p>The CGI.pm distribution is copyright 1995-2007, Lincoln D. Stein. It is distributed under the Artistic License 2.0. It is currently maintained by Lee Johnson with help from many contributors.</p>
<p>Address bug reports and comments to: https://github.com/leejo/CGI.pm/issues</p>
<p>The original bug tracker can be found at: https://rt.cpan.org/Public/Dist/Display.html?Queue=CGI.pm</p>
<p>When sending bug reports, please provide the version of CGI.pm, the version of Perl, the name and version of your Web server, and the name and version of the operating system you are using. If the problem is even remotely browser dependent, please provide information about the affected browsers as well.</p> <h2>SEE ALSO</h2>
<p>Carp, CGI::Base, CGI::BasePlus, CGI::Request, CGI::MiniSvr, CGI::Form, CGI::Response.</p>
