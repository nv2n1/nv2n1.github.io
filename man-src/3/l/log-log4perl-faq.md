---
title: "Log::Log4perl::FAQ(3)"
name: "log-log4perl-faq"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-faq/"
description: "Log::Log4perl::FAQ – Frequently Asked Questions on Log::Log4perl"
---

<p>Log::Log4perl::FAQ – Frequently Asked Questions on Log::Log4perl</p> <h2>DESCRIPTION</h2>
<p>This FAQ shows a wide variety of commonly encountered logging tasks and how to solve them in the most elegant way with Log::Log4perl. Most of the time, this will be just a matter of smartly configuring your Log::Log4perl configuration files.</p> <h3>Why use Log::Log4perl instead of any other logging module on CPAN?</h3>
<p>That's a good question. There's dozens of logging modules on CPAN. When it comes to logging, people typically think: &quot;Aha. Writing out debug and error messages. Debug is lower than error. Easy. I'm gonna write my own.&quot; Writing a logging module is like a rite of passage for every Perl programmer, just like writing your own templating system.</p>
<p>Of course, after getting the basics right, features need to be added. You'd like to write a timestamp with every message. Then timestamps with microseconds. Then messages need to be written to both the screen and a log file.</p>
<p>And, as your application grows in size you might wonder: Why doesn't my logging system scale along with it? You would like to switch on logging in selected parts of the application, and not all across the board, because this kills performance. This is when people turn to Log::Log4perl, because it handles all of that.</p>
<p>Avoid this costly switch.</p>
<p>Use &quot;Log::Log4perl&quot; right from the start. &quot;Log::Log4perl&quot;'s &quot;:easy&quot; mode supports easy logging in simple scripts:</p>

<pre>    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;easy_init($DEBUG);
    DEBUG &quot;A low-level message&quot;;
    ERROR &quot;Won't make it until level gets increased to ERROR&quot;;
</pre>
<p>And when your application inevitably grows, your logging system grows with it without you having to change any code.</p>
<p>Please, don't re-invent logging. &quot;Log::Log4perl&quot; is here, it's easy to use, it scales, and covers many areas you haven't thought of yet, but will enter soon.</p> <h3>What's the easiest way to use Log4perl?</h3>
<p>If you just want to get all the comfort of logging, without much overhead, use <i>Stealth Loggers</i>. If you use Log::Log4perl in &quot;:easy&quot; mode like</p>

<pre>    use Log::Log4perl qw(:easy);
</pre>
<p>you'll have the following functions available in the current package:</p>

<pre>    DEBUG(&quot;message&quot;);
    INFO(&quot;message&quot;);
    WARN(&quot;message&quot;);
    ERROR(&quot;message&quot;);
    FATAL(&quot;message&quot;);
</pre>
<p>Just make sure that every package of your code where you're using them in pulls in &quot;use Log::Log4perl qw(:easy)&quot; first, then you're set. Every stealth logger's category will be equivalent to the name of the package it's located in.</p>
<p>These stealth loggers will be absolutely silent until you initialize Log::Log4perl in your main program with either</p>

<pre>        # Define any Log4perl behavior
    Log::Log4perl-&gt;init(&quot;foo.conf&quot;);
</pre>
<p>(using a full-blown Log4perl config file) or the super-easy method</p>

<pre>        # Just log to STDERR
    Log::Log4perl-&gt;easy_init($DEBUG);
</pre>
<p>or the parameter-style method with a complexity somewhat in between:</p>

<pre>        # Append to a log file
    Log::Log4perl-&gt;easy_init( { level   =&gt; $DEBUG,
                                file    =&gt; &quot;&gt;&gt;test.log&quot; } );
</pre>
<p>For more info, please check out &quot;Stealth Loggers&quot; in Log::Log4perl.</p> <h3>How can I simply log all my ERROR messages to a file?</h3>
<p>After pulling in the &quot;Log::Log4perl&quot; module, just initialize its behavior by passing in a configuration to its &quot;init&quot; method as a string reference. Then, obtain a logger instance and write out a message with its &quot;error()&quot; method:</p>

<pre>    use Log::Log4perl qw(get_logger);
        # Define configuration
    my $conf = q(
        log4perl.logger                    = ERROR, FileApp
        log4perl.appender.FileApp          = Log::Log4perl::Appender::File
        log4perl.appender.FileApp.filename = test.log
        log4perl.appender.FileApp.layout   = PatternLayout
        log4perl.appender.FileApp.layout.ConversionPattern = %d&gt; %m%n
    );
        # Initialize logging behavior
    Log::Log4perl-&gt;init( \$conf );
        # Obtain a logger instance
    my $logger = get_logger(&quot;Bar::Twix&quot;);
    $logger-&gt;error(&quot;Oh my, a dreadful error!&quot;);
    $logger-&gt;warn(&quot;Oh my, a dreadful warning!&quot;);
</pre>
<p>This will append something like</p>

<pre>    2002/10/29 20:11:55&gt; Oh my, a dreadful error!
</pre>
<p>to the log file &quot;test.log&quot;. How does this all work?</p>
<p>While the Log::Log4perl &quot;init()&quot; method typically takes the name of a configuration file as its input parameter like in</p>

<pre>    Log::Log4perl-&gt;init( &quot;/path/mylog.conf&quot; );
</pre>
<p>the example above shows how to pass in a configuration as text in a scalar reference.</p>
<p>The configuration as shown defines a logger of the root category, which has an appender of type &quot;Log::Log4perl::Appender::File&quot; attached. The line</p>

<pre>    log4perl.logger = ERROR, FileApp
</pre>
<p>doesn't list a category, defining a root logger. Compare that with</p>

<pre>    log4perl.logger.Bar.Twix = ERROR, FileApp
</pre>
<p>which would define a logger for the category &quot;Bar::Twix&quot;, showing probably different behavior. &quot;FileApp&quot; on the right side of the assignment is an arbitrarily defined variable name, which is only used to somehow reference an appender defined later on.</p>
<p>Appender settings in the configuration are defined as follows:</p>

<pre>    log4perl.appender.FileApp          = Log::Log4perl::Appender::File
    log4perl.appender.FileApp.filename = test.log
</pre>
<p>It selects the file appender of the &quot;Log::Log4perl::Appender&quot; hierarchy, which will append to the file &quot;test.log&quot; if it already exists. If we wanted to overwrite a potentially existing file, we would have to explicitly set the appropriate &quot;Log::Log4perl::Appender::File&quot; parameter &quot;mode&quot;:</p>

<pre>    log4perl.appender.FileApp          = Log::Log4perl::Appender::File
    log4perl.appender.FileApp.filename = test.log
    log4perl.appender.FileApp.mode     = write
</pre>
<p>Also, the configuration defines a PatternLayout format, adding the nicely formatted current date and time, an arrow (&gt;) and a space before the messages, which is then followed by a newline:</p>

<pre>    log4perl.appender.FileApp.layout   = PatternLayout
    log4perl.appender.FileApp.layout.ConversionPattern = %d&gt; %m%n
</pre>
<p>Obtaining a logger instance and actually logging something is typically done in a different system part as the Log::Log4perl initialisation section, but in this example, it's just done right after init for the sake of compactness:</p>

<pre>        # Obtain a logger instance
    my $logger = get_logger(&quot;Bar::Twix&quot;);
    $logger-&gt;error(&quot;Oh my, a dreadful error!&quot;);
</pre>
<p>This retrieves an instance of the logger of the category &quot;Bar::Twix&quot;, which, as all other categories, inherits behavior from the root logger if no other loggers are defined in the initialization section.</p>
<p>The &quot;error()&quot; method fires up a message, which the root logger catches. Its priority is equal to or higher than the root logger's priority (ERROR), which causes the root logger to forward it to its attached appender. By contrast, the following</p>

<pre>    $logger-&gt;warn(&quot;Oh my, a dreadful warning!&quot;);
</pre>
<p>doesn't make it through, because the root logger sports a higher setting (ERROR and up) than the WARN priority of the message.</p> <h3>How can I install Log::Log4perl on Microsoft Windows?</h3>
<p>You can install Log::Log4perl using the CPAN client.</p>
<p>Alternatively you can install it using</p>

<pre>    ppm install Log-Log4perl
</pre>
<p>if you're using ActiveState perl.</p>
<p>That's it! Afterwards, just create a Perl script like</p>

<pre>    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;easy_init($DEBUG);
    my $logger = get_logger(&quot;Twix::Bar&quot;);
    $logger-&gt;debug(&quot;Watch me!&quot;);
</pre>
<p>and run it. It should print something like</p>

<pre>    2002/11/06 01:22:05 Watch me!
</pre>
<p>If you find that something doesn't work, please let us know at log4perl-devel@lists.sourceforge.net -- we'll appreciate it. Have fun!</p> <h3>How can I include global (thread-specific) data in my log messages?</h3>
<p>Say, you're writing a web application and want all your log messages to include the current client's IP address. Most certainly, you don't want to include it in each and every log message like in</p>

<pre>    $logger-&gt;debug( $r-&gt;connection-&gt;remote_ip,
                    &quot; Retrieving user data from DB&quot; );
</pre>
<p>do you? Instead, you want to set it in a global data structure and have Log::Log4perl include it automatically via a PatternLayout setting in the configuration file:</p>

<pre>    log4perl.appender.FileApp.layout.ConversionPattern = %X{ip} %m%n
</pre>
<p>The conversion specifier %X{ip} references an entry under the key &quot;ip&quot; in the global &quot;MDC&quot; (mapped diagnostic context) table, which you've set once via</p>

<pre>    Log::Log4perl::MDC-&gt;put(&quot;ip&quot;, $r-&gt;connection-&gt;remote_ip);
</pre>
<p>at the start of the request handler. Note that this is a <i>static</i> (class) method, there's no logger object involved. You can use this method with as many key/value pairs as you like as long as you reference them under different names.</p>
<p>The mappings are stored in a global hash table within Log::Log4perl. Luckily, because the thread model in 5.8.0 doesn't share global variables between threads unless they're explicitly marked as such, there's no problem with multi-threaded environments.</p>
<p>For more details on the MDC, please refer to &quot;Mapped Diagnostic Context (MDC)&quot; in Log::Log4perl and Log::Log4perl::MDC.</p> <h3>My application is already logging to a file. How can I duplicate all messages to also go to the screen?</h3>
<p>Assuming that you already have a Log4perl configuration file like</p>

<pre>    log4perl.logger                    = DEBUG, FileApp
    log4perl.appender.FileApp          = Log::Log4perl::Appender::File
    log4perl.appender.FileApp.filename = test.log
    log4perl.appender.FileApp.layout   = PatternLayout
    log4perl.appender.FileApp.layout.ConversionPattern = %d&gt; %m%n
</pre>
<p>and log statements all over your code, it's very easy with Log4perl to have the same messages both printed to the logfile and the screen. No reason to change your code, of course, just add another appender to the configuration file and you're done:</p>

<pre>    log4perl.logger                    = DEBUG, FileApp, ScreenApp
    log4perl.appender.FileApp          = Log::Log4perl::Appender::File
    log4perl.appender.FileApp.filename = test.log
    log4perl.appender.FileApp.layout   = PatternLayout
    log4perl.appender.FileApp.layout.ConversionPattern = %d&gt; %m%n
    log4perl.appender.ScreenApp          = Log::Log4perl::Appender::Screen
    log4perl.appender.ScreenApp.stderr   = 0
    log4perl.appender.ScreenApp.layout   = PatternLayout
    log4perl.appender.ScreenApp.layout.ConversionPattern = %d&gt; %m%n
</pre>
<p>The configuration file above is assuming that both appenders are active in the same logger hierarchy, in this case the &quot;root&quot; category. But even if you've got file loggers defined in several parts of your system, belonging to different logger categories, each logging to different files, you can gobble up all logged messages by defining a root logger with a screen appender, which would duplicate messages from all your file loggers to the screen due to Log4perl's appender inheritance. Check</p>

<pre>    http://www.perl.com/pub/a/2002/09/11/log4perl.html
</pre>
<p>for details. Have fun!</p> <h3>How can I make sure my application logs a message when it dies unexpectedly?</h3>
<p>Whenever you encounter a fatal error in your application, instead of saying something like</p>

<pre>    open FILE, &quot;&lt;blah&quot; or die &quot;Can't open blah -- bailing out!&quot;;
</pre>
<p>just use Log::Log4perl's fatal functions instead:</p>

<pre>    my $log = get_logger(&quot;Some::Package&quot;);
    open FILE, &quot;&lt;blah&quot; or $log-&gt;logdie(&quot;Can't open blah -- bailing out!&quot;);
</pre>
<p>This will both log the message with priority FATAL according to your current Log::Log4perl configuration and then call Perl's &quot;die()&quot; afterwards to terminate the program. It works the same with stealth loggers (see &quot;Stealth Loggers&quot; in Log::Log4perl), all you need to do is call</p>

<pre>    use Log::Log4perl qw(:easy);
    open FILE, &quot;&lt;blah&quot; or LOGDIE &quot;Can't open blah -- bailing out!&quot;;
</pre>
<p>What can you do if you're using some library which doesn't use Log::Log4perl and calls &quot;die()&quot; internally if something goes wrong? Use a $SIG{__DIE__} pseudo signal handler</p>

<pre>    use Log::Log4perl qw(get_logger);
    $SIG{__DIE__} = sub {
        if($^S) {
            # We're in an eval {} and don't want log
            # this message but catch it later
            return;
        }
        local $Log::Log4perl::caller_depth =
              $Log::Log4perl::caller_depth + 1;
        my $logger = get_logger(&quot;&quot;);
        $logger-&gt;fatal(@_);
        die @_; # Now terminate really
    };
</pre>
<p>This will catch every &quot;die()&quot;-Exception of your application or the modules it uses. In case you want to It will fetch a root logger and pass on the &quot;die()&quot;-Message to it. If you make sure you've configured with a root logger like this:</p>

<pre>    Log::Log4perl-&gt;init(\q{
        log4perl.category         = FATAL, Logfile
        log4perl.appender.Logfile = Log::Log4perl::Appender::File
        log4perl.appender.Logfile.filename = fatal_errors.log
        log4perl.appender.Logfile.layout = \
                   Log::Log4perl::Layout::PatternLayout
        log4perl.appender.Logfile.layout.ConversionPattern = %F{1}-%L (%M)&gt; %m%n
    });
</pre>
<p>then all &quot;die()&quot; messages will be routed to a file properly. The line</p>

<pre>     local $Log::Log4perl::caller_depth =
           $Log::Log4perl::caller_depth + 1;
</pre>
<p>in the pseudo signal handler above merits a more detailed explanation. With the setup above, if a module calls &quot;die()&quot; in one of its functions, the fatal message will be logged in the signal handler and not in the original function -- which will cause the %F, %L and %M placeholders in the pattern layout to be replaced by the filename, the line number and the function/method name of the signal handler, not the error-throwing module. To adjust this, Log::Log4perl has the $caller_depth variable, which defaults to 0, but can be set to positive integer values to offset the caller level. Increasing it by one will cause it to log the calling function's parameters, not the ones of the signal handler. See &quot;Using Log::Log4perl from wrapper classes&quot; in Log::Log4perl for more details.</p> <h3>How can I hook up the LWP library with Log::Log4perl?</h3>
<p>Or, to put it more generally: How can you utilize a third-party library's embedded logging and debug statements in Log::Log4perl? How can you make them print to configurable appenders, turn them on and off, just as if they were regular Log::Log4perl logging statements?</p>
<p>The easiest solution is to map the third-party library logging statements to Log::Log4perl's stealth loggers via a typeglob assignment.</p>
<p>As an example, let's take LWP, one of the most popular Perl modules, which makes handling WWW requests and responses a breeze. Internally, LWP uses its own logging and debugging system, utilizing the following calls inside the LWP code (from the LWP::Debug man page):</p>

<pre>        # Function tracing
    LWP::Debug::trace('send()');
        # High-granular state in functions
    LWP::Debug::debug('url ok');
        # Data going over the wire
    LWP::Debug::conns(&quot;read $n bytes: $data&quot;);
</pre>
<p>First, let's assign Log::Log4perl priorities to these functions: I'd suggest that &quot;debug()&quot; messages have priority &quot;INFO&quot;, &quot;trace()&quot; uses &quot;DEBUG&quot; and &quot;conns()&quot; also logs with &quot;DEBUG&quot; -- although your mileage may certainly vary.</p>
<p>Now, in order to transparently hook up LWP::Debug with Log::Log4perl, all we have to do is say</p>

<pre>    package LWP::Debug;
    use Log::Log4perl qw(:easy);
    *trace = *INFO;
    *conns = *DEBUG;
    *debug = *DEBUG;
    package main;
    # ... go on with your regular program ...
</pre>
<p>at the beginning of our program. In this way, every time the, say, &quot;LWP::UserAgent&quot; module calls &quot;LWP::Debug::trace()&quot;, it will implicitly call <b>INFO()</b>, which is the &quot;info()&quot; method of a stealth logger defined for the Log::Log4perl category &quot;LWP::Debug&quot;. Is this cool or what?</p>
<p>Here's a complete program:</p>

<pre>    use LWP::UserAgent;
    use HTTP::Request::Common;
    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;easy_init(
        { category =&gt; &quot;LWP::Debug&quot;,
          level    =&gt; $DEBUG,
          layout   =&gt; &quot;%r %p %M-%L %m%n&quot;,
        });
    package LWP::Debug;
    use Log::Log4perl qw(:easy);
    *trace = *INFO;
    *conns = *DEBUG;
    *debug = *DEBUG;
    package main;
    my $ua = LWP::UserAgent-&gt;new();
    my $resp = $ua-&gt;request(GET &quot;http://amazon.com&quot;);
    if($resp-&gt;is_success()) {
        print &quot;Success: Received &quot;,
              length($resp-&gt;content()), &quot;\n&quot;;
    } else {
        print &quot;Error: &quot;, $resp-&gt;code(), &quot;\n&quot;;
    }
</pre>
<p>This will generate the following output on STDERR:</p>

<pre>    174 INFO LWP::UserAgent::new-164 ()
    208 INFO LWP::UserAgent::request-436 ()
    211 INFO LWP::UserAgent::send_request-294 GET http://amazon.com
    212 DEBUG LWP::UserAgent::_need_proxy-1123 Not proxied
    405 INFO LWP::Protocol::http::request-122 ()
    859 DEBUG LWP::Protocol::collect-206 read 233 bytes
    863 DEBUG LWP::UserAgent::request-443 Simple response: Found
    869 INFO LWP::UserAgent::request-436 ()
    871 INFO LWP::UserAgent::send_request-294
     GET http://www.amazon.com:80/exec/obidos/gateway_redirect
    872 DEBUG LWP::UserAgent::_need_proxy-1123 Not proxied
    873 INFO LWP::Protocol::http::request-122 ()
    1016 DEBUG LWP::UserAgent::request-443 Simple response: Found
    1020 INFO LWP::UserAgent::request-436 ()
    1022 INFO LWP::UserAgent::send_request-294
     GET http://www.amazon.com/exec/obidos/subst/home/home.html/
    1023 DEBUG LWP::UserAgent::_need_proxy-1123 Not proxied
    1024 INFO LWP::Protocol::http::request-122 ()
    1382 DEBUG LWP::Protocol::collect-206 read 632 bytes
    ...
    2605 DEBUG LWP::Protocol::collect-206 read 77 bytes
    2607 DEBUG LWP::UserAgent::request-443 Simple response: OK
    Success: Received 42584
</pre>
<p>Of course, in this way, the embedded logging and debug statements within LWP can be utilized in any Log::Log4perl way you can think of. You can have them sent to different appenders, block them based on the category and everything else Log::Log4perl has to offer.</p>
<p>Only drawback of this method: Steering logging behavior via category is always based on the &quot;LWP::Debug&quot; package. Although the logging statements reflect the package name of the issuing module properly, the stealth loggers in &quot;LWP::Debug&quot; are all of the category &quot;LWP::Debug&quot;. This implies that you can't control the logging behavior based on the package that's <i>initiating</i> a log request (e.g. LWP::UserAgent) but only based on the package that's actually <i>executing</i> the logging statement, &quot;LWP::Debug&quot; in this case.</p>
<p>To work around this conundrum, we need to write a wrapper function and plant it into the &quot;LWP::Debug&quot; package. It will determine the caller and create a logger bound to a category with the same name as the caller's package:</p>

<pre>    package LWP::Debug;
    use Log::Log4perl qw(:levels get_logger);
    sub l4p_wrapper {
        my($prio, @message) = @_;
        $Log::Log4perl::caller_depth += 2;
        get_logger(scalar caller(1))-&gt;log($prio, @message);
        $Log::Log4perl::caller_depth -= 2;
    }
    no warnings 'redefine';
    *trace = sub { l4p_wrapper($INFO, @_); };
    *debug = *conns = sub { l4p_wrapper($DEBUG, @_); };
    package main;
    # ... go on with your main program ...
</pre>
<p>This is less performant than the previous approach, because every log request will request a reference to a logger first, then call the wrapper, which will in turn call the appropriate log function.</p>
<p>This hierarchy shift has to be compensated for by increasing $Log::Log4perl::caller_depth by 2 before calling the log function and decreasing it by 2 right afterwards. Also, the &quot;l4p_wrapper&quot; function shown above calls <a href="/docs/linux/man/1-caller/">caller</a>(1) which determines the name of the package <i>two</i> levels down the calling hierarchy (and therefore compensates for both the wrapper function and the anonymous subroutine calling it).</p>
<p>&quot;no warnings 'redefine'&quot; suppresses a warning Perl would generate otherwise upon redefining &quot;LWP::Debug&quot;'s &quot;trace()&quot;, &quot;debug()&quot; and &quot;conns()&quot; functions. In case you use a perl prior to 5.6.x, you need to manipulate $^W instead.</p>
<p>To make things easy for you when dealing with LWP, Log::Log4perl 0.47 introduces &quot;Log::Log4perl-&gt;infiltrate_lwp()&quot; which does exactly the above.</p> <h3>What if I need dynamic values in a static Log4perl configuration file?</h3>
<p>Say, your application uses Log::Log4perl for logging and therefore comes with a Log4perl configuration file, specifying the logging behavior. But, you also want it to take command line parameters to set values like the name of the log file. How can you have both a static Log4perl configuration file and a dynamic command line interface?</p>
<p>As of Log::Log4perl 0.28, every value in the configuration file can be specified as a <i>Perl hook</i>. So, instead of saying</p>

<pre>    log4perl.appender.Logfile.filename = test.log
</pre>
<p>you could just as well have a Perl subroutine deliver the value dynamically:</p>

<pre>    log4perl.appender.Logfile.filename = sub { logfile(); };
</pre>
<p>given that &quot;logfile()&quot; is a valid function in your &quot;main&quot; package returning a string containing the path to the log file.</p>
<p>Or, think about using the value of an environment variable:</p>

<pre>    log4perl.appender.DBI.user = sub { $ENV{USERNAME} };
</pre>
<p>When &quot;Log::Log4perl-&gt;init()&quot; parses the configuration file, it will notice the assignment above because of its &quot;sub {...}&quot; pattern and treat it in a special way: It will evaluate the subroutine (which can contain arbitrary Perl code) and take its return value as the right side of the assignment.</p>
<p>A typical application would be called like this on the command line:</p>

<pre>    app                # log file is &quot;test.log&quot;
    app -l mylog.txt   # log file is &quot;mylog.txt&quot;
</pre>
<p>Here's some sample code implementing the command line interface above:</p>

<pre>    use Log::Log4perl qw(get_logger);
    use Getopt::Std;
    getopt('l:', \our %OPTS);
    my $conf = q(
    log4perl.category.Bar.Twix         = WARN, Logfile
    log4perl.appender.Logfile          = Log::Log4perl::Appender::File
    log4perl.appender.Logfile.filename = sub { logfile(); };
    log4perl.appender.Logfile.layout   = SimpleLayout
    );
    Log::Log4perl::init(\$conf);
    my $logger = get_logger(&quot;Bar::Twix&quot;);
    $logger-&gt;error(&quot;Blah&quot;);
    ###########################################
    sub logfile {
    ###########################################
        if(exists $OPTS{l}) {
            return $OPTS{l};
        } else {
            return &quot;test.log&quot;;
        }
    }
</pre>
<p>Every Perl hook may contain arbitrary perl code, just make sure to fully qualify eventual variable names (e.g. %main::OPTS instead of %OPTS).</p>
<p><b>SECURITY NOTE</b>: this feature means arbitrary perl code can be embedded in the config file. In the rare case where the people who have access to your config file are different from the people who write your code and shouldn't have execute rights, you might want to call</p>

<pre>    $Log::Log4perl::Config-&gt;allow_code(0);
</pre>
<p>before you call <b>init()</b>. This will prevent Log::Log4perl from executing <i>any</i> Perl code in the config file (including code for custom conversion specifiers (see &quot;Custom cspecs&quot; in Log::Log4perl::Layout::PatternLayout).</p> <h3>How can I roll over my logfiles automatically at midnight?</h3>
<p>Long-running applications tend to produce ever-increasing logfiles. For backup and cleanup purposes, however, it is often desirable to move the current logfile to a different location from time to time and start writing a new one.</p>
<p>This is a non-trivial task, because it has to happen in sync with the logging system in order not to lose any messages in the process.</p>
<p>Luckily, <i>Mark Pfeiffer</i>'s &quot;Log::Dispatch::FileRotate&quot; appender works well with Log::Log4perl to rotate your logfiles in a variety of ways.</p>
<p>Note, however, that having the application deal with rotating a log file is not cheap. Among other things, it requires locking the log file with every write to avoid race conditions. There are good reasons to use external rotators like &quot;newsyslog&quot; instead. See the entry &quot;How can I rotate a logfile with newsyslog?&quot; in the FAQ for more information on how to configure it.</p>
<p>When using &quot;Log::Dispatch::FileRotate&quot;, all you have to do is specify it in your Log::Log4perl configuration file and your logfiles will be rotated automatically.</p>
<p>You can choose between rolling based on a maximum size (&quot;roll if greater than 10 MB&quot;) or based on a date pattern (&quot;roll everyday at midnight&quot;). In both cases, &quot;Log::Dispatch::FileRotate&quot; allows you to define a number &quot;max&quot; of saved files to keep around until it starts overwriting the oldest ones. If you set the &quot;max&quot; parameter to 2 and the name of your logfile is &quot;test.log&quot;, &quot;Log::Dispatch::FileRotate&quot; will move &quot;test.log&quot; to &quot;test.log.1&quot; on the first rollover. On the second rollover, it will move &quot;test.log.1&quot; to &quot;test.log.2&quot; and then &quot;test.log&quot; to &quot;test.log.1&quot;. On the third rollover, it will move &quot;test.log.1&quot; to &quot;test.log.2&quot; (therefore discarding the old &quot;test.log.2&quot;) and &quot;test.log&quot; to &quot;test.log.1&quot;. And so forth. This way, there's always going to be a maximum of 2 saved log files around.</p>
<p>Here's an example of a Log::Log4perl configuration file, defining a daily rollover at midnight (date pattern &quot;yyyy-MM-dd&quot;), keeping a maximum of 5 saved logfiles around:</p>

<pre>    log4perl.category         = WARN, Logfile
    log4perl.appender.Logfile = Log::Dispatch::FileRotate
    log4perl.appender.Logfile.filename    = test.log
    log4perl.appender.Logfile.max         = 5
    log4perl.appender.Logfile.DatePattern = yyyy-MM-dd
    log4perl.appender.Logfile.TZ          = PST
    log4perl.appender.Logfile.layout = \
        Log::Log4perl::Layout::PatternLayout
    log4perl.appender.Logfile.layout.ConversionPattern = %d %m %n
</pre>
<p>Please see the &quot;Log::Dispatch::FileRotate&quot; documentation for details. &quot;Log::Dispatch::FileRotate&quot; is available on CPAN.</p> <h3>What's the easiest way to turn off all logging, even with a lengthy Log4perl configuration file?</h3>
<p>In addition to category-based levels and appender thresholds, Log::Log4perl supports system-wide logging thresholds. This is the minimum level the system will require of any logging events in order for them to make it through to any configured appenders.</p>
<p>For example, putting the line</p>

<pre>    log4perl.threshold = ERROR
</pre>
<p>anywhere in your configuration file will limit any output to any appender to events with priority of ERROR or higher (ERROR or FATAL that is).</p>
<p>However, in order to suppress all logging entirely, you need to use a priority that's higher than FATAL: It is simply called &quot;OFF&quot;, and it is never used by any logger. By definition, it is higher than the highest defined logger level.</p>
<p>Therefore, if you keep the line</p>

<pre>    log4perl.threshold = OFF
</pre>
<p>somewhere in your Log::Log4perl configuration, the system will be quiet as a graveyard. If you deactivate the line (e.g. by commenting it out), the system will, upon config reload, snap back to normal operation, providing logging messages according to the rest of the configuration file again.</p> <h3>How can I log DEBUG and above to the screen and INFO and above to a file?</h3>
<p>You need one logger with two appenders attached to it:</p>

<pre>    log4perl.logger = DEBUG, Screen, File
    log4perl.appender.Screen   = Log::Log4perl::Appender::Screen
    log4perl.appender.Screen.layout = SimpleLayout
    log4perl.appender.File   = Log::Log4perl::Appender::File
    log4perl.appender.File.filename = test.log
    log4perl.appender.File.layout = SimpleLayout
    log4perl.appender.Screen.Threshold = INFO
</pre>
<p>Since the file logger isn't supposed to get any messages with a priority less than INFO, the appender's &quot;Threshold&quot; setting blocks those out, although the logger forwards them.</p>
<p>It's a common mistake to think you can define two loggers for this, but it won't work unless those two loggers have different categories. If you wanted to log all DEBUG and above messages from the Foo::Bar module to a file and all INFO and above messages from the Quack::Schmack module to the screen, then you could have defined two loggers with different levels &quot;log4perl.logger.Foo.Bar&quot; (level INFO) and &quot;log4perl.logger.Quack.Schmack&quot; (level DEBUG) and assigned the file appender to the former and the screen appender to the latter. But what we wanted to accomplish was to route all messages, regardless of which module (or category) they came from, to both appenders. The only way to accomplish this is to define the root logger with the lower level (DEBUG), assign both appenders to it, and block unwanted messages at the file appender (&quot;Threshold&quot; set to INFO).</p> <h3>I keep getting duplicate log messages! What's wrong?</h3>
<p>Having several settings for related categories in the Log4perl configuration file sometimes leads to a phenomenon called &quot;message duplication&quot;. It can be very confusing at first, but if thought through properly, it turns out that Log4perl behaves as advertised. But, don't despair, of course there's a number of ways to avoid message duplication in your logs.</p>
<p>Here's a sample Log4perl configuration file that produces the phenomenon:</p>

<pre>    log4perl.logger.Cat        = ERROR, Screen
    log4perl.logger.Cat.Subcat = WARN, Screen
    log4perl.appender.Screen   = Log::Log4perl::Appender::Screen
    log4perl.appender.Screen.layout = SimpleLayout
</pre>
<p>It defines two loggers, one for category &quot;Cat&quot; and one for &quot;Cat::Subcat&quot;, which is obviously a subcategory of &quot;Cat&quot;. The parent logger has a priority setting of ERROR, the child is set to the lower &quot;WARN&quot; level.</p>
<p>Now imagine the following code in your program:</p>

<pre>    my $logger = get_logger(&quot;Cat.Subcat&quot;);
    $logger-&gt;warn(&quot;Warning!&quot;);
</pre>
<p>What do you think will happen? An unexperienced Log4perl user might think: &quot;Well, the message is being sent with level WARN, so the &quot;Cat::Subcat&quot; logger will accept it and forward it to the attached &quot;Screen&quot; appender. Then, the message will percolate up the logger hierarchy, find the &quot;Cat&quot; logger, which will suppress the message because of its ERROR setting.&quot; But, perhaps surprisingly, what you'll get with the code snippet above is not one but two log messages written to the screen:</p>

<pre>    WARN - Warning!
    WARN - Warning!
</pre>
<p>What happened? The culprit is that once the logger &quot;Cat::Subcat&quot; decides to fire, it will forward the message <i>unconditionally</i> to all directly or indirectly attached appenders. The &quot;Cat&quot; logger will never be asked if it wants the message or not -- the message will just be pushed through to the appender attached to &quot;Cat&quot;.</p>
<p>One way to prevent the message from bubbling up the logger hierarchy is to set the &quot;additivity&quot; flag of the subordinate logger to 0:</p>

<pre>    log4perl.logger.Cat            = ERROR, Screen
    log4perl.logger.Cat.Subcat     = WARN, Screen
    log4perl.additivity.Cat.Subcat = 0
    log4perl.appender.Screen   = Log::Log4perl::Appender::Screen
    log4perl.appender.Screen.layout = SimpleLayout
</pre>
<p>The message will now be accepted by the &quot;Cat::Subcat&quot; logger, forwarded to its appender, but then &quot;Cat::Subcat&quot; will suppress any further action. While this setting avoids duplicate messages as seen before, it is often not the desired behavior. Messages percolating up the hierarchy are a useful Log4perl feature.</p>
<p>If you're defining <i>different</i> appenders for the two loggers, one other option is to define an appender threshold for the higher-level appender. Typically it is set to be equal to the logger's level setting:</p>

<pre>    log4perl.logger.Cat           = ERROR, Screen1
    log4perl.logger.Cat.Subcat    = WARN, Screen2
    log4perl.appender.Screen1   = Log::Log4perl::Appender::Screen
    log4perl.appender.Screen1.layout = SimpleLayout
    log4perl.appender.Screen1.Threshold = ERROR
    log4perl.appender.Screen2   = Log::Log4perl::Appender::Screen
    log4perl.appender.Screen2.layout = SimpleLayout
</pre>
<p>Since the &quot;Screen1&quot; appender now blocks every message with a priority less than ERROR, even if the logger in charge lets it through, the message percolating up the hierarchy is being blocked at the last minute and <i>not</i> appended to &quot;Screen1&quot;.</p>
<p>So far, we've been operating well within the boundaries of the Log4j standard, which Log4perl adheres to. However, if you would really, really like to use a single appender and keep the message percolation intact without having to deal with message duplication, there's a non-standard solution for you:</p>

<pre>    log4perl.logger.Cat        = ERROR, Screen
    log4perl.logger.Cat.Subcat = WARN, Screen
    log4perl.appender.Screen   = Log::Log4perl::Appender::Screen
    log4perl.appender.Screen.layout = SimpleLayout
    log4perl.oneMessagePerAppender = 1
</pre>
<p>The &quot;oneMessagePerAppender&quot; flag will suppress duplicate messages to the same appender. Again, that's non-standard. But way cool :).</p> <h3>How can I configure Log::Log4perl to send me email if something happens?</h3>
<p>Some incidents require immediate action. You can't wait until someone checks the log files, you need to get notified on your pager right away.</p>
<p>The easiest way to do that is by using the &quot;Log::Dispatch::Email::MailSend&quot; module as an appender. It comes with the &quot;Log::Dispatch&quot; bundle and allows you to specify recipient and subject of outgoing emails in the Log4perl configuration file:</p>

<pre>    log4perl.category = FATAL, Mailer
    log4perl.appender.Mailer         = Log::Dispatch::Email::MailSend
    log4perl.appender.Mailer.to      = drone@pageme.net
    log4perl.appender.Mailer.subject = Something's broken!
    log4perl.appender.Mailer.layout  = SimpleLayout
</pre>
<p>The message of every log incident this appender gets will then be forwarded to the given email address. Check the &quot;Log::Dispatch::Email::MailSend&quot; documentation for details. And please make sure there's not a flood of email messages sent out by your application, filling up the recipient's inbox.</p>
<p>There's one caveat you need to know about: The &quot;Log::Dispatch::Email&quot; hierarchy of appenders turns on <i>buffering</i> by default. This means that the appender will not send out messages right away but wait until a certain threshold has been reached. If you'd rather have your alerts sent out immediately, use</p>

<pre>    log4perl.appender.Mailer.buffered = 0
</pre>
<p>to turn buffering off.</p> <h3>How can I write my own appender?</h3>
<p>First off, Log::Log4perl comes with a set of standard appenders. Then, there's a lot of Log4perl-compatible appenders already available on CPAN: Just run a search for &quot;Log::Dispatch&quot; on http://search.cpan.org and chances are that what you're looking for has already been developed, debugged and been used successfully in production -- no need for you to reinvent the wheel.</p>
<p>Also, Log::Log4perl ships with a nifty database appender named Log::Log4perl::Appender::DBI -- check it out if talking to databases is your desire.</p>
<p>But if you're up for a truly exotic task, you might have to write an appender yourself. That's very easy -- it takes no longer than a couple of minutes.</p>
<p>Say, we wanted to create an appender of the class &quot;ColorScreenAppender&quot;, which logs messages to the screen in a configurable color. Just create a new class in &quot;ColorScreenAppender.pm&quot;:</p>

<pre>    package ColorScreenAppender;
</pre>
<p>Now let's assume that your Log::Log4perl configuration file &quot;test.conf&quot; looks like this:</p>

<pre>    log4perl.logger = INFO, ColorApp
    log4perl.appender.ColorApp=ColorScreenAppender
    log4perl.appender.ColorApp.color=blue
    log4perl.appender.ColorApp.layout = PatternLayout
    log4perl.appender.ColorApp.layout.ConversionPattern=%d %m %n
</pre>
<p>This will cause Log::Log4perl on &quot;init()&quot; to look for a class ColorScreenAppender and call its constructor <b>new()</b>. Let's add <b>new()</b> to ColorScreenAppender.pm:</p>

<pre>    sub new {
        my($class, %options) = @_;
        my $self = { %options };
        bless $self, $class;
        return $self;
    }
</pre>
<p>To initialize this appender, Log::Log4perl will call and pass all attributes of the appender as defined in the configuration file to the constructor as name/value pairs (in this case just one):</p>

<pre>    ColorScreenAppender-&gt;new(color =&gt; &quot;blue&quot;);
</pre>
<p>The <b>new()</b> method listed above stores the contents of the %options hash in the object's instance data hash (referred to by $self). That's all for initializing a new appender with Log::Log4perl.</p>
<p>Second, ColorScreenAppender needs to expose a &quot;log()&quot; method, which will be called by Log::Log4perl every time it thinks the appender should fire. Along with the object reference (as usual in Perl's object world), <b>log()</b> will receive a list of name/value pairs, of which only the one under the key &quot;message&quot; shall be of interest for now since it is the message string to be logged. At this point, Log::Log4perl has already taken care of joining the message to be a single string.</p>
<p>For our special appender ColorScreenAppender, we're using the Term::ANSIColor module to colorize the output:</p>

<pre>    use Term::ANSIColor;
    sub log {
        my($self, %params) = @_;
        print colored($params{message},
                      $self-&gt;{color});
    }
</pre>
<p>The color (as configured in the Log::Log4perl configuration file) is available as $self-&gt;{color} in the appender object. Don't forget to return</p>

<pre>    1;
</pre>
<p>at the end of ColorScreenAppender.pm and you're done. Install the new appender somewhere where perl can find it and try it with a test script like</p>

<pre>    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;init(&quot;test.conf&quot;);
    ERROR(&quot;blah&quot;);
</pre>
<p>to see the new colored output. Is this cool or what?</p>
<p>And it gets even better: You can write dynamically generated appender classes using the &quot;Class::Prototyped&quot; module. Here's an example of an appender prepending every outgoing message with a configurable number of bullets:</p>

<pre>    use Class::Prototyped;
    my $class = Class::Prototyped-&gt;newPackage(
      &quot;MyAppenders::Bulletizer&quot;,
      bullets =&gt; 1,
      log     =&gt; sub {
        my($self, %params) = @_;
        print &quot;*&quot; x $self-&gt;bullets(),
              $params{message};
      },
    );
    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;init(\ q{
      log4perl.logger = INFO, Bully
      log4perl.appender.Bully=MyAppenders::Bulletizer
      log4perl.appender.Bully.bullets=3
      log4perl.appender.Bully.layout = PatternLayout
      log4perl.appender.Bully.layout.ConversionPattern=%m %n
    });
        # ... prints: &quot;***Boo!\n&quot;;
    INFO &quot;Boo!&quot;;
</pre> <h3>How can I drill down on references before logging them?</h3>
<p>If you've got a reference to a nested structure or object, then you probably don't want to log it as &quot;HASH(0x81141d4)&quot; but rather dump it as something like</p>

<pre>    $VAR1 = {
              'a' =&gt; 'b',
              'd' =&gt; 'e'
            };
</pre>
<p>via a module like Data::Dumper. While it's syntactically correct to say</p>

<pre>    $logger-&gt;debug(Data::Dumper::Dumper($ref));
</pre>
<p>this call imposes a huge performance penalty on your application if the message is suppressed by Log::Log4perl, because Data::Dumper will perform its expensive operations in any case, because it doesn't know that its output will be thrown away immediately.</p>
<p>As of Log::Log4perl 0.28, there's a better way: Use the message output filter format as in</p>

<pre>    $logger-&gt;debug( {filter =&gt; \&amp;Data::Dumper::Dumper,
                     value  =&gt; $ref} );
</pre>
<p>and Log::Log4perl won't call the filter function unless the message really gets written out to an appender. Just make sure to pass the whole slew as a reference to a hash specifying a filter function (as a sub reference) under the key &quot;filter&quot; and the value to be passed to the filter function in &quot;value&quot;). When it comes to logging, Log::Log4perl will call the filter function, pass the &quot;value&quot; as an argument and log the return value. Saves you serious cycles.</p> <h3>How can I collect all FATAL messages in an extra log file?</h3>
<p>Suppose you have employed Log4perl all over your system and you've already activated logging in various subsystems. On top of that, without disrupting any other settings, how can you collect all FATAL messages all over the system and send them to a separate log file?</p>
<p>If you define a root logger like this:</p>

<pre>    log4perl.logger                  = FATAL, File
    log4perl.appender.File           = Log::Log4perl::Appender::File
    log4perl.appender.File.filename  = /tmp/fatal.txt
    log4perl.appender.File.layout    = PatternLayout
    log4perl.appender.File.layout.ConversionPattern= %d %m %n
        # !!! Something's missing ...
</pre>
<p>you'll be surprised to not only receive all FATAL messages issued anywhere in the system, but also everything else -- gazillions of ERROR, WARN, INFO and even DEBUG messages will end up in your fatal.txt logfile! Reason for this is Log4perl's (or better: Log4j's) appender additivity. Once a lower-level logger decides to fire, the message is going to be forwarded to all appenders upstream -- without further priority checks with their attached loggers.</p>
<p>There's a way to prevent this, however: If your appender defines a minimum threshold, only messages of this priority or higher are going to be logged. So, just add</p>

<pre>    log4perl.appender.File.Threshold = FATAL
</pre>
<p>to the configuration above, and you'll get what you wanted in the first place: An overall system FATAL message collector.</p> <h3>How can I bundle several log messages into one?</h3>
<p>Would you like to tally the messages arriving at your appender and dump out a summary once they're exceeding a certain threshold? So that something like</p>

<pre>    $logger-&gt;error(&quot;Blah&quot;);
    $logger-&gt;error(&quot;Blah&quot;);
    $logger-&gt;error(&quot;Blah&quot;);
</pre>
<p>won't be logged as</p>

<pre>    Blah
    Blah
    Blah
</pre>
<p>but as</p>

<pre>    [3] Blah
</pre>
<p>instead? If you'd like to hold off on logging a message until it has been sent a couple of times, you can roll that out by creating a buffered appender.</p>
<p>Let's define a new appender like</p>

<pre>    package TallyAppender;
    sub new {
        my($class, %options) = @_;
        my $self = { maxcount =&gt; 5,
                     %options
                   };
        bless $self, $class;
        $self-&gt;{last_message}        = &quot;&quot;;
        $self-&gt;{last_message_count}  = 0;
        return $self;
    }
</pre>
<p>with two additional instance variables &quot;last_message&quot; and &quot;last_message_count&quot;, storing the content of the last message sent and a counter of how many times this has happened. Also, it features a configuration parameter &quot;maxcount&quot; which defaults to 5 in the snippet above but can be set in the Log4perl configuration file like this:</p>

<pre>    log4perl.logger = INFO, A
    log4perl.appender.A=TallyAppender
    log4perl.appender.A.maxcount = 3
</pre>
<p>The main tallying logic lies in the appender's &quot;log&quot; method, which is called every time Log4perl thinks a message needs to get logged by our appender:</p>

<pre>    sub log {
        my($self, %params) = @_;
            # Message changed? Print buffer.
        if($self-&gt;{last_message} and
           $params{message} ne $self-&gt;{last_message}) {
            print &quot;[$self-&gt;{last_message_count}]: &quot; .
                  &quot;$self-&gt;{last_message}&quot;;
            $self-&gt;{last_message_count} = 1;
            $self-&gt;{last_message} = $params{message};
            return;
        }
        $self-&gt;{last_message_count}++;
        $self-&gt;{last_message} = $params{message};
            # Threshold exceeded? Print, reset counter
        if($self-&gt;{last_message_count} &gt;=
           $self-&gt;{maxcount}) {
            print &quot;[$self-&gt;{last_message_count}]: &quot; .
                  &quot;$params{message}&quot;;
            $self-&gt;{last_message_count} = 0;
            $self-&gt;{last_message}       = &quot;&quot;;
            return;
        }
    }
</pre>
<p>We basically just check if the oncoming message in $param{message} is equal to what we've saved before in the &quot;last_message&quot; instance variable. If so, we're increasing &quot;last_message_count&quot;. We print the message in two cases: If the new message is different than the buffered one, because then we need to dump the old stuff and store the new. Or, if the counter exceeds the threshold, as defined by the &quot;maxcount&quot; configuration parameter.</p>
<p>Please note that the appender always gets the fully rendered message and just compares it as a whole -- so if there's a date/timestamp in there, that might confuse your logic. You can work around this by specifying %m %n as a layout and add the date later on in the appender. Or, make the comparison smart enough to omit the date.</p>
<p>At last, don't forget what happens if the program is being shut down. If there's still messages in the buffer, they should be printed out at that point. That's easy to do in the appender's DESTROY method, which gets called at object destruction time:</p>

<pre>    sub DESTROY {
        my($self) = @_;
        if($self-&gt;{last_message_count}) {
            print &quot;[$self-&gt;{last_message_count}]: &quot; .
                  &quot;$self-&gt;{last_message}&quot;;
            return;
        }
    }
</pre>
<p>This will ensure that none of the buffered messages are lost. Happy buffering!</p> <h3>I want to log ERROR and WARN messages to different files! How can I do that?</h3>
<p>Let's assume you wanted to have each logging statement written to a different file, based on the statement's priority. Messages with priority &quot;WARN&quot; are supposed to go to &quot;/tmp/app.warn&quot;, events prioritized as &quot;ERROR&quot; should end up in &quot;/tmp/app.error&quot;.</p>
<p>Now, if you define two appenders &quot;AppWarn&quot; and &quot;AppError&quot; and assign them both to the root logger, messages bubbling up from any loggers below will be logged by both appenders because of Log4perl's message propagation feature. If you limit their exposure via the appender threshold mechanism and set &quot;AppWarn&quot;'s threshold to &quot;WARN&quot; and &quot;AppError&quot;'s to &quot;ERROR&quot;, you'll still get &quot;ERROR&quot; messages in &quot;AppWarn&quot;, because &quot;AppWarn&quot;'s &quot;WARN&quot; setting will just filter out messages with a <i>lower</i> priority than &quot;WARN&quot; -- &quot;ERROR&quot; is higher and will be allowed to pass through.</p>
<p>What we need for this is a Log4perl <i>Custom Filter</i>, available with Log::Log4perl 0.30.</p>
<p>Both appenders need to verify that the priority of the oncoming messages exactly <i>matches</i> the priority the appender is supposed to log messages of. To accomplish this task, let's define two custom filters, &quot;MatchError&quot; and &quot;MatchWarn&quot;, which, when attached to their appenders, will limit messages passed on to them to those matching a given priority:</p>

<pre>    log4perl.logger = WARN, AppWarn, AppError
        # Filter to match level ERROR
    log4perl.filter.MatchError = Log::Log4perl::Filter::LevelMatch
    log4perl.filter.MatchError.LevelToMatch  = ERROR
    log4perl.filter.MatchError.AcceptOnMatch = true
        # Filter to match level WARN
    log4perl.filter.MatchWarn  = Log::Log4perl::Filter::LevelMatch
    log4perl.filter.MatchWarn.LevelToMatch  = WARN
    log4perl.filter.MatchWarn.AcceptOnMatch = true
        # Error appender
    log4perl.appender.AppError = Log::Log4perl::Appender::File
    log4perl.appender.AppError.filename = /tmp/app.err
    log4perl.appender.AppError.layout   = SimpleLayout
    log4perl.appender.AppError.Filter   = MatchError
        # Warning appender
    log4perl.appender.AppWarn = Log::Log4perl::Appender::File
    log4perl.appender.AppWarn.filename = /tmp/app.warn
    log4perl.appender.AppWarn.layout   = SimpleLayout
    log4perl.appender.AppWarn.Filter   = MatchWarn
</pre>
<p>The appenders &quot;AppWarn&quot; and &quot;AppError&quot; defined above are logging to &quot;/tmp/app.warn&quot; and &quot;/tmp/app.err&quot; respectively and have the custom filters &quot;MatchWarn&quot; and &quot;MatchError&quot; attached. This setup will direct all WARN messages, issued anywhere in the system, to /tmp/app.warn (and ERROR messages to /tmp/app.error) -- without any overlaps.</p> <h3>On our server farm, Log::Log4perl configuration files differ slightly from host to host. Can I roll them all into one?</h3>
<p>You sure can, because Log::Log4perl allows you to specify attribute values dynamically. Let's say that one of your appenders expects the host's IP address as one of its attributes. Now, you could certainly roll out different configuration files for every host and specify the value like</p>

<pre>    log4perl.appender.MyAppender    = Log::Log4perl::Appender::SomeAppender
    log4perl.appender.MyAppender.ip = 10.0.0.127
</pre>
<p>but that's a maintenance nightmare. Instead, you can have Log::Log4perl figure out the IP address at configuration time and set the appender's value correctly:</p>

<pre>        # Set the IP address dynamically
    log4perl.appender.MyAppender    = Log::Log4perl::Appender::SomeAppender
    log4perl.appender.MyAppender.ip = sub { \
       use Sys::Hostname; \
       use Socket; \
       return inet_ntoa(scalar gethostbyname hostname); \
    }
</pre>
<p>If Log::Log4perl detects that an attribute value starts with something like &quot;sub {...&quot;, it will interpret it as a perl subroutine which is to be executed once at configuration time (not runtime!) and its return value is to be used as the attribute value. This comes in handy for rolling out applications where Log::Log4perl configuration files show small host-specific differences, because you can deploy the unmodified application distribution on all instances of the server farm.</p> <h3>Log4perl doesn't interpret my backslashes correctly!</h3>
<p>If you're using Log4perl's feature to specify the configuration as a string in your program (as opposed to a separate configuration file), chances are that you've written it like this:</p>

<pre>    # *** WRONG! ***
    Log::Log4perl-&gt;init( \ &lt;&lt;END_HERE);
        log4perl.logger = WARN, A1
        log4perl.appender.A1 = Log::Log4perl::Appender::Screen
        log4perl.appender.A1.layout = \
            Log::Log4perl::Layout::PatternLayout
        log4perl.appender.A1.layout.ConversionPattern = %m%n
    END_HERE
    # *** WRONG! ***
</pre>
<p>and you're getting the following error message:</p>

<pre>    Layout not specified for appender A1 at .../Config.pm line 342.
</pre>
<p>What's wrong? The problem is that you're using a here-document with substitution enabled (&quot;&lt;&lt;END_HERE&quot;) and that Perl won't interpret backslashes at line-ends as continuation characters but will essentially throw them out. So, in the code above, the layout line will look like</p>

<pre>    log4perl.appender.A1.layout =
</pre>
<p>to Log::Log4perl which causes it to report an error. To interpret the backslash at the end of the line correctly as a line-continuation character, use the non-interpreting mode of the here-document like in</p>

<pre>    # *** RIGHT! ***
    Log::Log4perl-&gt;init( \ &lt;&lt;'END_HERE');
        log4perl.logger = WARN, A1
        log4perl.appender.A1 = Log::Log4perl::Appender::Screen
        log4perl.appender.A1.layout = \
            Log::Log4perl::Layout::PatternLayout
        log4perl.appender.A1.layout.ConversionPattern = %m%n
    END_HERE
    # *** RIGHT! ***
</pre>
<p>(note the single quotes around 'END_HERE') or use &quot;q{...}&quot; instead of a here-document and Perl will treat the backslashes at line-end as intended.</p> <h3>I want to suppress certain messages based on their content!</h3>
<p>Let's assume you've plastered all your functions with Log4perl statements like</p>

<pre>    sub some_func {
        INFO(&quot;Begin of function&quot;);
        # ... Stuff happens here ...
        INFO(&quot;End of function&quot;);
    }
</pre>
<p>to issue two log messages, one at the beginning and one at the end of each function. Now you want to suppress the message at the beginning and only keep the one at the end, what can you do? You can't use the category mechanism, because both messages are issued from the same package.</p>
<p>Log::Log4perl's custom filters (0.30 or better) provide an interface for the Log4perl user to step in right before a message gets logged and decide if it should be written out or suppressed, based on the message content or other parameters:</p>

<pre>    use Log::Log4perl qw(:easy);
    Log::Log4perl::init( \ &lt;&lt;'EOT' );
        log4perl.logger             = INFO, A1
        log4perl.appender.A1        = Log::Log4perl::Appender::Screen
        log4perl.appender.A1.layout = \
            Log::Log4perl::Layout::PatternLayout
        log4perl.appender.A1.layout.ConversionPattern = %m%n
        log4perl.filter.M1 = Log::Log4perl::Filter::StringMatch
        log4perl.filter.M1.StringToMatch = Begin
        log4perl.filter.M1.AcceptOnMatch = false
        log4perl.appender.A1.Filter = M1
EOT
</pre>
<p>The last four statements in the configuration above are defining a custom filter &quot;M1&quot; of type &quot;Log::Log4perl::Filter::StringMatch&quot;, which comes with Log4perl right out of the box and allows you to define a text pattern to match (as a perl regular expression) and a flag &quot;AcceptOnMatch&quot; indicating if a match is supposed to suppress the message or let it pass through.</p>
<p>The last line then assigns this filter to the &quot;A1&quot; appender, which will call it every time it receives a message to be logged and throw all messages out <i>not</i> matching the regular expression &quot;Begin&quot;.</p>
<p>Instead of using the standard &quot;Log::Log4perl::Filter::StringMatch&quot; filter, you can define your own, simply using a perl subroutine:</p>

<pre>    log4perl.filter.ExcludeBegin  = sub { !/Begin/ }
    log4perl.appender.A1.Filter   = ExcludeBegin
</pre>
<p>For details on custom filters, check Log::Log4perl::Filter.</p> <h3>My new module uses Log4perl -- but what happens if the calling program didn't configure it?</h3>
<p>If a Perl module uses Log::Log4perl, it will typically rely on the calling program to initialize it. If it is using Log::Log4perl in &quot;:easy&quot; mode, like in</p>

<pre>    package MyMod;
    use Log::Log4perl qw(:easy);
    sub foo {
        DEBUG(&quot;In foo&quot;);
    }
    1;
</pre>
<p>and the calling program doesn't initialize Log::Log4perl at all (e.g. because it has no clue that it's available), Log::Log4perl will silently ignore all logging messages. However, if the module is using Log::Log4perl in regular mode like in</p>

<pre>    package MyMod;
    use Log::Log4perl qw(get_logger);
    sub foo {
        my $logger = get_logger(&quot;&quot;);
        $logger-&gt;debug(&quot;blah&quot;);
    }
    1;
</pre>
<p>and the main program is just using the module like in</p>

<pre>    use MyMode;
    MyMode::foo();
</pre>
<p>then Log::Log4perl will also ignore all logging messages but issue a warning like</p>

<pre>    Log4perl: Seems like no initialization happened.
    Forgot to call init()?
</pre>
<p>(only once!) to remind novice users to not forget to initialize the logging system before using it. However, if you want to suppress this message, just add the &quot;:nowarn&quot; target to the module's &quot;use Log::Log4perl&quot; call:</p>

<pre>    use Log::Log4perl qw(get_logger :nowarn);
</pre>
<p>This will have Log::Log4perl silently ignore all logging statements if no initialization has taken place. If, instead of using <b>init()</b>, you're using Log4perl's API to define loggers and appenders, the same notification happens if no call to <b>add_appenders()</b> is made, i.e. no appenders are defined.</p>
<p>If the module wants to figure out if some other program part has already initialized Log::Log4perl, it can do so by calling</p>

<pre>    Log::Log4perl::initialized()
</pre>
<p>which will return a true value in case Log::Log4perl has been initialized and a false value if not.</p> <h3>How can I synchronize access to an appender?</h3>
<p>If you're using the same instance of an appender in multiple processes, and each process is passing on messages to the appender in parallel, you might end up with overlapping log entries.</p>
<p>Typical scenarios include a file appender that you create in the main program, and which will then be shared between the parent and a forked child process. Or two separate processes, each initializing a Log4perl file appender on the same logfile.</p>
<p>Log::Log4perl won't synchronize access to the shared logfile by default. Depending on your operating system's flush mechanism, buffer size and the size of your messages, there's a small chance of an overlap.</p>
<p>The easiest way to prevent overlapping messages in logfiles written to by multiple processes is setting the file appender's &quot;syswrite&quot; flag along with a file write mode of &quot;append&quot;. This makes sure that &quot;Log::Log4perl::Appender::File&quot; uses &quot;syswrite()&quot; (which is guaranteed to run uninterrupted) instead of &quot;print()&quot; which might buffer the message or get interrupted by the OS while it is writing. And in &quot;append&quot; mode, the OS kernel ensures that multiple processes share one end-of-file marker, ensuring that each process writes to the <i>real</i> end of the file. (The value of &quot;append&quot; for the &quot;mode&quot; parameter is the default setting in Log4perl's file appender so you don't have to set it explicitly.)</p>

<pre>      # Guarantees atomic writes
    log4perl.category.Bar.Twix          = WARN, Logfile
    log4perl.appender.Logfile           = Log::Log4perl::Appender::File
    log4perl.appender.Logfile.mode      = append
    log4perl.appender.Logfile.syswrite  = 1
    log4perl.appender.Logfile.filename  = test.log
    log4perl.appender.Logfile.layout    = SimpleLayout
</pre>
<p>Another guaranteed way of having messages separated with any kind of appender is putting a Log::Log4perl::Appender::Synchronized composite appender in between Log::Log4perl and the real appender. It will make sure to let messages pass through this virtual gate one by one only.</p>
<p>Here's a sample configuration to synchronize access to a file appender:</p>

<pre>    log4perl.category.Bar.Twix          = WARN, Syncer
    log4perl.appender.Logfile           = Log::Log4perl::Appender::File
    log4perl.appender.Logfile.autoflush = 1
    log4perl.appender.Logfile.filename  = test.log
    log4perl.appender.Logfile.layout    = SimpleLayout
    log4perl.appender.Syncer            = Log::Log4perl::Appender::Synchronized
    log4perl.appender.Syncer.appender   = Logfile
</pre>
<p>&quot;Log::Log4perl::Appender::Synchronized&quot; uses the &quot;IPC::Shareable&quot; module and its semaphores, which will slow down writing the log messages, but ensures sequential access featuring atomic checks. Check Log::Log4perl::Appender::Synchronized for details.</p> <h3>Can I use Log::Log4perl with log4j's Chainsaw?</h3>
<p>Yes, Log::Log4perl can be configured to send its events to log4j's graphical log UI <i>Chainsaw</i>.</p>
<p>Here's how it works:</p>
<ul> <li>Get Guido Carls' &lt;gcarls@cpan.org&gt; Log::Log4perl extension &quot;Log::Log4perl::Layout::XMLLayout&quot; from CPAN and install it:  <pre>    perl -MCPAN -eshell
    cpan&gt; install Log::Log4perl::Layout::XMLLayout
    </pre> </li> <li>Install and start Chainsaw, which is part of the &quot;log4j&quot; distribution now (see http://jakarta.apache.org/log4j ). Create a configuration file like  <pre>  &lt;log4j:configuration debug=&quot;true&quot;&gt;
    &lt;plugin name=&quot;XMLSocketReceiver&quot;
            class=&quot;org.apache.log4j.net.XMLSocketReceiver&quot;&gt;
      &lt;param name=&quot;decoder&quot; value=&quot;org.apache.log4j.xml.XMLDecoder&quot;/&gt;
      &lt;param name=&quot;Port&quot; value=&quot;4445&quot;/&gt;
    &lt;/plugin&gt;
    &lt;root&gt; &lt;level value=&quot;debug&quot;/&gt; &lt;/root&gt;
  &lt;/log4j:configuration&gt;
    </pre> <p>and name it e.g. &quot;config.xml&quot;. Then start Chainsaw like</p>  <pre>  java -Dlog4j.debug=true -Dlog4j.configuration=config.xml \
    -classpath &quot;.:log4j-1.3alpha.jar:log4j-chainsaw-1.3alpha.jar&quot; \
    org.apache.log4j.chainsaw.LogUI
    </pre> <p>and watch the GUI coming up.</p> </li> <li>Configure Log::Log4perl to use a socket appender with an XMLLayout, pointing to the host/port where Chainsaw (as configured above) is waiting with its XMLSocketReceiver:  <pre>  use Log::Log4perl qw(get_logger);
  use Log::Log4perl::Layout::XMLLayout;
  my $conf = q(
    log4perl.category.Bar.Twix          = WARN, Appender
    log4perl.appender.Appender          = Log::Log4perl::Appender::Socket
    log4perl.appender.Appender.PeerAddr = localhost
    log4perl.appender.Appender.PeerPort = 4445
    log4perl.appender.Appender.layout   = Log::Log4perl::Layout::XMLLayout
  );
  Log::Log4perl::init(\$conf);
    # Nasty hack to suppress encoding header
  my $app = Log::Log4perl::appenders-&gt;{&quot;Appender&quot;};
  $app-&gt;layout()-&gt;{enc_set} = 1;
  my $logger = get_logger(&quot;Bar.Twix&quot;);
  $logger-&gt;error(&quot;One&quot;);
    </pre> <p>The nasty hack shown in the code snippet above is currently (October 2003) necessary, because Chainsaw expects XML messages to arrive in a format like</p>  <pre>  &lt;log4j:event logger=&quot;Bar.Twix&quot;
               timestamp=&quot;1066794904310&quot;
               level=&quot;ERROR&quot;
               thread=&quot;10567&quot;&gt;
    &lt;log4j:message&gt;&lt;![CDATA[Two]]&gt;&lt;/log4j:message&gt;
    &lt;log4j:NDC&gt;&lt;![CDATA[undef]]&gt;&lt;/log4j:NDC&gt;
    &lt;log4j:locationInfo class=&quot;main&quot;
      method=&quot;main&quot;
      file=&quot;./t&quot;
      line=&quot;32&quot;&gt;
    &lt;/log4j:locationInfo&gt;
  &lt;/log4j:event&gt;
    </pre> <p>without a preceding</p>  <pre>  &lt;?xml version = &quot;1.0&quot; encoding = &quot;iso8859-1&quot;?&gt;
    </pre> <p>which Log::Log4perl::Layout::XMLLayout applies to the first event sent over the socket.</p> </li>
</ul>
<p>See figure 1 for a screenshot of Chainsaw in action, receiving events from the Perl script shown above.</p>
<p>Many thanks to Chainsaw's Scott Deboy &lt;sdeboy@comotivsystems.com&gt; for his support!</p> <h3>How can I run Log::Log4perl under mod_perl?</h3>
<p>In persistent environments it's important to play by the rules outlined in section &quot;Initialize once and only once&quot; in Log::Log4perl. If you haven't read this yet, please go ahead and read it right now. It's very important.</p>
<p>And no matter if you use a startup handler to <b>init()</b> Log::Log4perl or use the <b>init_once()</b> strategy (added in 0.42), either way you're very likely to have unsynchronized writes to logfiles.</p>
<p>If Log::Log4perl is configured with a log file appender, and it is initialized via the Apache startup handler, the file handle created initially will be shared among all Apache processes. Similarly, with the <b>init_once()</b> approach: although every process has a separate L4p configuration, processes are gonna share the appender file <i>names</i> instead, effectively opening several different file handles on the same file.</p>
<p>Now, having several appenders using the same file handle or having several appenders logging to the same file unsynchronized, this might result in overlapping messages. Sometimes, this is acceptable. If it's not, here's two strategies:</p>
<ul> <li>Use the Log::Log4perl::Appender::Synchronized appender to connect to your file appenders. Here's the writeup: http://log4perl.sourceforge.net/releases/Log-Log4perl/docs/html/Log/Log4perl/FAQ.html#23804</li> <li>Use a different logfile for every process like in  <pre>     #log4perl.conf
     ...
     log4perl.appender.A1.filename = sub { &quot;mylog.$$.log&quot; }
    </pre> </li>
</ul> <h3>My program already uses <b>warn()</b> and <b>die()</b>. How can I switch to Log4perl?</h3>
<p>If your program already uses Perl's &quot;warn()&quot; function to spew out error messages and you'd like to channel those into the Log4perl world, just define a &quot;__WARN__&quot; handler where your program or module resides:</p>

<pre>    use Log::Log4perl qw(:easy);
    $SIG{__WARN__} = sub {
        local $Log::Log4perl::caller_depth =
            $Log::Log4perl::caller_depth + 1;
        WARN @_;
    };
</pre>
<p>Why the &quot;local&quot; setting of $Log::Log4perl::caller_depth? If you leave that out, &quot;PatternLayout&quot; conversion specifiers like %M or %F (printing the current function/method and source filename) will refer to where the __WARN__ handler resides, not the environment Perl's &quot;warn()&quot; function was issued from. Increasing &quot;caller_depth&quot; adjusts for this offset. Having it &quot;local&quot;, makes sure the level gets set back after the handler exits.</p>
<p>Once done, if your program does something like</p>

<pre>    sub some_func {
        warn &quot;Here's a warning&quot;;
    }
</pre>
<p>you'll get (depending on your Log::Log4perl configuration) something like</p>

<pre>    2004/02/19 20:41:02-main::some_func: Here's a warning at ./t line 25.
</pre>
<p>in the appropriate appender instead of having a screen full of STDERR messages. It also works with the &quot;Carp&quot; module and its &quot;carp()&quot; and &quot;cluck()&quot; functions.</p>
<p>If, on the other hand, catching &quot;die()&quot; and friends is required, a &quot;__DIE__&quot; handler is appropriate:</p>

<pre>    $SIG{__DIE__} = sub {
        if($^S) {
            # We're in an eval {} and don't want log
            # this message but catch it later
            return;
        }
        local $Log::Log4perl::caller_depth =
            $Log::Log4perl::caller_depth + 1;
        LOGDIE @_;
    };
</pre>
<p>This will call Log4perl's &quot;LOGDIE()&quot; function, which will log a fatal error and then call <b>die()</b> internally, causing the program to exit. Works equally well with &quot;Carp&quot;'s &quot;croak()&quot; and &quot;confess()&quot; functions.</p> <h3>Some module prints messages to STDERR. How can I funnel them to Log::Log4perl?</h3>
<p>If a module you're using doesn't use Log::Log4perl but prints logging messages to STDERR instead, like</p>

<pre>    ########################################
    package IgnorantModule;
    ########################################
    sub some_method {
        print STDERR &quot;Parbleu! An error!\n&quot;;
    }
    1;
</pre>
<p>there's still a way to capture these messages and funnel them into Log::Log4perl, even without touching the module. What you need is a trapper module like</p>

<pre>    ########################################
    package Trapper;
    ########################################
    use Log::Log4perl qw(:easy);
    sub TIEHANDLE {
        my $class = shift;
        bless [], $class;
    }
    sub PRINT {
        my $self = shift;
        $Log::Log4perl::caller_depth++;
        DEBUG @_;
        $Log::Log4perl::caller_depth--;
    }
    1;
</pre>
<p>and a &quot;tie&quot; command in the main program to tie STDERR to the trapper module along with regular Log::Log4perl initialization:</p>

<pre>    ########################################
    package main;
    ########################################
    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;easy_init(
        {level  =&gt; $DEBUG,
         file   =&gt; 'stdout',   # make sure not to use stderr here!
         layout =&gt; &quot;%d %M: %m%n&quot;,
        });
    tie *STDERR, &quot;Trapper&quot;;
</pre>
<p>Make sure not to use STDERR as Log::Log4perl's file appender here (which would be the default in &quot;:easy&quot; mode), because it would end up in an endless recursion.</p>
<p>Now, calling</p>

<pre>    IgnorantModule::some_method();
</pre>
<p>will result in the desired output</p>

<pre>    2004/05/06 11:13:04 IgnorantModule::some_method: Parbleu! An error!
</pre> <h3>How come PAR (Perl Archive Toolkit) creates executables which then can't find their Log::Log4perl appenders?</h3>
<p>If not instructed otherwise, &quot;Log::Log4perl&quot; dynamically pulls in appender classes found in its configuration. If you specify</p>

<pre>    #!/usr/bin/perl
    # mytest.pl
    use Log::Log4perl qw(get_logger);
    my $conf = q(
      log4perl.category.Bar.Twix = WARN, Logfile
      log4perl.appender.Logfile  = Log::Log4perl::Appender::Screen
      log4perl.appender.Logfile.layout = SimpleLayout
    );
    Log::Log4perl::init(\$conf);
    my $logger = get_logger(&quot;Bar::Twix&quot;);
    $logger-&gt;error(&quot;Blah&quot;);
</pre>
<p>then &quot;Log::Log4perl::Appender::Screen&quot; will be pulled in while the program runs, not at compile time. If you have PAR compile the script above to an executable binary via</p>

<pre>    pp -o mytest mytest.pl
</pre>
<p>and then run &quot;mytest&quot; on a machine without having Log::Log4perl installed, you'll get an error message like</p>

<pre>    ERROR: can't load appenderclass 'Log::Log4perl::Appender::Screen'
    Can't locate Log/Log4perl/Appender/Screen.pm in @INC ...
</pre>
<p>Why? At compile time, &quot;pp&quot; didn't realize that &quot;Log::Log4perl::Appender::Screen&quot; would be needed later on and didn't wrap it into the executable created. To avoid this, either say &quot;use Log::Log4perl::Appender::Screen&quot; in the script explicitly or compile it with</p>

<pre>    pp -o mytest -M Log::Log4perl::Appender::Screen mytest.pl
</pre>
<p>to make sure the appender class gets included.</p> <h3>How can I access a custom appender defined in the configuration?</h3>
<p>Any appender defined in the configuration file or somewhere in the code can be accessed later via &quot;Log::Log4perl-&gt;appender_by_name(&quot;appender_name&quot;)&quot;, which returns a reference of the appender object.</p>
<p>Once you've got a hold of the object, it can be queried or modified to your liking. For example, see the custom &quot;IndentAppender&quot; defined below: After calling &quot;init()&quot; to define the Log4perl settings, the appender object is retrieved to call its &quot;indent_more()&quot; and &quot;indent_less()&quot; methods to control indentation of messages:</p>

<pre>    package IndentAppender;
    sub new {
        bless { indent =&gt; 0 }, $_[0];
    }
    sub indent_more  { $_[0]-&gt;{indent}++ }
    sub indent_less  { $_[0]-&gt;{indent}-- }
    sub log {
        my($self, %params) = @_;
        print &quot; &quot; x $self-&gt;{indent}, $params{message};
    }
    package main;
    use Log::Log4perl qw(:easy);
    my $conf = q(
    log4perl.category          = DEBUG, Indented
    log4perl.appender.Indented = IndentAppender
    log4perl.appender.Indented.layout = Log::Log4perl::Layout::SimpleLayout
    );
    Log::Log4perl::init(\$conf);
    my $appender = Log::Log4perl-&gt;appender_by_name(&quot;Indented&quot;);
    DEBUG &quot;No indentation&quot;;
    $appender-&gt;indent_more();
    DEBUG &quot;One more&quot;;
    $appender-&gt;indent_more();
    DEBUG &quot;Two more&quot;;
    $appender-&gt;indent_less();
    DEBUG &quot;One less&quot;;
</pre>
<p>As you would expect, this will print</p>

<pre>    DEBUG - No indentation
     DEBUG - One more
      DEBUG - Two more
     DEBUG - One less
</pre>
<p>because the very appender used by Log4perl is modified dynamically at runtime.</p> <h3>I don't know if Log::Log4perl is installed. How can I prepare my script?</h3>
<p>In case your script needs to be prepared for environments that may or may not have Log::Log4perl installed, there's a trick.</p>
<p>If you put the following BEGIN blocks at the top of the program, you'll be able to use the <b>DEBUG()</b>, <b>INFO()</b>, etc. macros in Log::Log4perl's &quot;:easy&quot; mode. If Log::Log4perl is installed in the target environment, the regular Log::Log4perl rules apply. If not, all of <b>DEBUG()</b>, <b>INFO()</b>, etc. are &quot;stubbed&quot; out, i.e. they turn into no-ops:</p>

<pre>    use warnings;
    use strict;
    BEGIN {
        eval { require Log::Log4perl; };
        if($@) {
            print &quot;Log::Log4perl not installed - stubbing.\n&quot;;
            no strict qw(refs);
            *{&quot;main::$_&quot;} = sub { } for qw(DEBUG INFO WARN ERROR FATAL);
        } else {
            no warnings;
            print &quot;Log::Log4perl installed - life is good.\n&quot;;
            require Log::Log4perl::Level;
            Log::Log4perl::Level-&gt;import(__PACKAGE__);
            Log::Log4perl-&gt;import(qw(:easy));
            Log::Log4perl-&gt;easy_init($main::DEBUG);
        }
    }
        # The regular script begins ...
    DEBUG &quot;Hey now!&quot;;
</pre>
<p>This snippet will first probe for Log::Log4perl, and if it can't be found, it will alias <b>DEBUG()</b>, <b>INFO()</b>, with empty subroutines via typeglobs. If Log::Log4perl is available, its level constants are first imported ($DEBUG, $INFO, etc.) and then &quot;easy_init()&quot; gets called to initialize the logging system.</p> <h3>Can file appenders create files with different permissions?</h3>
<p>Typically, when &quot;Log::Log4perl::Appender::File&quot; creates a new file, its permissions are set to &quot;rw-r--r--&quot;. Why? Because your environment's <i>umask</i> most likely defaults to 0022, that's the standard setting.</p>
<p>What's a <i>umask</i>, you're asking? It's a template that's applied to the permissions of all newly created files. While calls like &quot;open(FILE, &quot;&gt;foo&quot;)&quot; will always try to create files in &quot;rw-rw-rw- &quot; mode, the system will apply the current <i>umask</i> template to determine the final permission setting. <i>umask</i> is a bit mask that's inverted and then applied to the requested permission setting, using a bitwise AND:</p>

<pre>    $request_permission &amp;~ $umask
</pre>
<p>So, a <i>umask</i> setting of 0000 (the leading 0 simply indicates an octal value) will create files in &quot;rw-rw-rw-&quot; mode, a setting of 0277 will use &quot;r--------&quot;, and the standard 0022 will use &quot;rw-r--r--&quot;.</p>
<p>As an example, if you want your log files to be created with &quot;rw-r--rw-&quot; permissions, use a <i>umask</i> of 0020 before calling Log::Log4perl-&gt;<b>init()</b>:</p>

<pre>    use Log::Log4perl;
    umask 0020;
        # Creates log.out in rw-r--rw mode
    Log::Log4perl-&gt;init(\ q{
        log4perl.logger = WARN, File
        log4perl.appender.File = Log::Log4perl::Appender::File
        log4perl.appender.File.filename = log.out
        log4perl.appender.File.layout = SimpleLayout
    });
</pre> <h3>Using Log4perl in an END block causes a problem!</h3>
<p>It's not easy to get to this error, but if you write something like</p>

<pre>    END { Log::Log4perl::get_logger()-&gt;debug(&quot;Hey there.&quot;); }
    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;easy_init($DEBUG);
</pre>
<p>it won't work. The reason is that &quot;Log::Log4perl&quot; defines an END block that cleans up all loggers. And perl will run END blocks in the reverse order as they're encountered in the compile phase, so in the scenario above, the END block will run <i>after</i> Log4perl has cleaned up its loggers.</p>
<p>Placing END blocks using Log4perl <i>after</i> a &quot;use Log::Log4perl&quot; statement fixes the problem:</p>

<pre>    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;easy_init($DEBUG);
    END { Log::Log4perl::get_logger()-&gt;debug(&quot;Hey there.&quot;); }
</pre>
<p>In this scenario, the shown END block is executed <i>before</i> Log4perl cleans up and the debug message will be processed properly.</p> <h3>Help! My appender is throwing a &quot;Wide character in print&quot; warning!</h3>
<p>This warning shows up when Unicode strings are printed without precautions. The warning goes away if the complaining appender is set to utf-8 mode:</p>

<pre>      # Either in the log4perl configuration file:
  log4perl.appender.Logfile.filename = test.log
  log4perl.appender.Logfile.utf8     = 1
      # Or, in easy mode:
  Log::Log4perl-&gt;easy_init( {
    level =&gt; $DEBUG,
    file  =&gt; &quot;:utf8&gt; test.log&quot;
  } );
</pre>
<p>If the complaining appender is a screen appender, set its &quot;utf8&quot; option:</p>

<pre>      log4perl.appender.Screen.stderr = 1
      log4perl.appender.Screen.utf8   = 1
</pre>
<p>Alternatively, &quot;binmode&quot; does the trick:</p>

<pre>      # Either STDOUT ...
    binmode(STDOUT, &quot;:utf8);
      # ... or STDERR.
    binmode(STDERR, &quot;:utf8);
</pre>
<p>Some background on this: Perl's strings are either byte strings or Unicode strings. &quot;Mike&quot; is a byte string. &quot;\x{30DE}\x{30A4}\x{30AF}&quot; is a Unicode string. Unicode strings are marked specially and are UTF-8 encoded internally.</p>
<p>If you print a byte string to STDOUT, all is well, because STDOUT is by default set to byte mode. However, if you print a Unicode string to STDOUT without precautions, &quot;perl&quot; will try to transform the Unicode string back to a byte string before printing it out. This is troublesome if the Unicode string contains 'wide' characters which can't be represented in Latin-1.</p>
<p>For example, if you create a Unicode string with three japanese Katakana characters as in</p>

<pre>    perl -le 'print &quot;\x{30DE}\x{30A4}\x{30AF}&quot;'
</pre>
<p>(coincidentally pronounced Ma-i-ku, the japanese pronunciation of &quot;Mike&quot;), STDOUT is in byte mode and the warning</p>

<pre>    Wide character in print at ./script.pl line 14.
</pre>
<p>appears. Setting STDOUT to UTF-8 mode as in</p>

<pre>    perl -le 'binmode(STDOUT, &quot;:utf8&quot;); print &quot;\x{30DE}\x{30A4}\x{30AF}&quot;'
</pre>
<p>will silently print the Unicode string to STDOUT in UTF-8. To see the characters printed, you'll need a UTF-8 terminal with a font including japanese Katakana characters.</p> <h3>How can I send errors to the screen, and debug messages to a file?</h3>
<p>Let's assume you want to maintain a detailed DEBUG output in a file and only messages of level ERROR and higher should be printed on the screen. Often times, developers come up with something like this:</p>

<pre>     # Wrong!!!
    log4perl.logger = DEBUG, FileApp
    log4perl.logger = ERROR, ScreenApp
     # Wrong!!!
</pre>
<p>This won't work, however. Logger definitions aren't additive, and the second statement will overwrite the first one. Log4perl versions below 1.04 were silently accepting this, leaving people confused why it wouldn't work as expected. As of 1.04, this will throw a <i>fatal error</i> to notify the user of the problem.</p>
<p>What you want to do instead, is this:</p>

<pre>    log4perl.logger                    = DEBUG, FileApp, ScreenApp
    log4perl.appender.FileApp          = Log::Log4perl::Appender::File
    log4perl.appender.FileApp.filename = test.log
    log4perl.appender.FileApp.layout   = SimpleLayout
    log4perl.appender.ScreenApp          = Log::Log4perl::Appender::Screen
    log4perl.appender.ScreenApp.stderr   = 0
    log4perl.appender.ScreenApp.layout   = SimpleLayout
       ### limiting output to ERROR messages
    log4perl.appender.ScreenApp.Threshold = ERROR
       ###
</pre>
<p>Note that without the second appender's &quot;Threshold&quot; setting, both appenders would receive all messages prioritized DEBUG and higher. With the threshold set to ERROR, the second appender will filter the messages as required.</p> <h3>Where should I put my logfiles?</h3>
<p>Your log files may go anywhere you want them, but the effective user id of the calling process must have write access.</p>
<p>If the log file doesn't exist at program start, Log4perl's file appender will create it. For this, it needs write access to the directory where the new file will be located in. If the log file already exists at startup, the process simply needs write access to the file. Note that it will need write access to the file's directory if you're encountering situations where the logfile gets recreated, e.g. during log rotation.</p>
<p>If Log::Log4perl is used by a web server application (e.g. in a CGI script or mod_perl), then the webserver's user (usually &quot;nobody&quot; or &quot;www&quot;) must have the permissions mentioned above.</p>
<p>To prepare your web server to use log4perl, we'd recommend:</p>

<pre>    webserver:~$ su -
    webserver:~# mkdir /var/log/cgiapps
    webserver:~# chown nobody:root /var/log/cgiapps/
    webserver:~# chown nobody:root -R /var/log/cgiapps/
    webserver:~# chmod 02755 -R /var/log/cgiapps/
</pre>
<p>Then set your /etc/log4perl.conf file to include:</p>

<pre>    log4perl.appender.FileAppndr1.filename =
        /var/log/cgiapps/&lt;app-name&gt;.log
</pre> <h3>How can my file appender deal with disappearing log files?</h3>
<p>The file appender that comes with Log4perl, Log::Log4perl::Appender::File, will open a specified log file at initialization time and will keep writing to it via a file handle.</p>
<p>In case the associated file goes way, messages written by a long-running process will still be written to the file handle. In case the file has been moved to a different location on the same file system, the writer will keep writing to it under the new filename. In case the file has been removed from the file system, the log messages will end up in nowhere land. This is not a bug in Log4perl, this is how Unix works. There is no error message in this case, because the writer has no idea that the file handle is not associated with a visible file.</p>
<p>To prevent the loss of log messages when log files disappear, the file appender's &quot;recreate&quot; option needs to be set to a true value:</p>

<pre>    log4perl.appender.Logfile.recreate = 1
</pre>
<p>This will instruct the file appender to check in regular intervals (default: 30 seconds) if the log file is still there. If it finds out that the file is missing, it will recreate it.</p>
<p>Continuously checking if the log file still exists is fairly expensive. For this reason it is only performed every 30 seconds. To change this interval, the option &quot;recreate_check_interval&quot; can be set to the number of seconds between checks. In the extreme case where the check should be performed before every write, it can even be set to 0:</p>

<pre>    log4perl.appender.Logfile.recreate = 1
    log4perl.appender.Logfile.recreate_check_interval = 0
</pre>
<p>To avoid having to check the file system so frequently, a signal handler can be set up:</p>

<pre>    log4perl.appender.Logfile.recreate = 1
    log4perl.appender.Logfile.recreate_check_signal = USR1
</pre>
<p>This will install a signal handler which will recreate a missing log file immediately when it receives the defined signal.</p>
<p>Note that the <b>init_and_watch()</b> method for Log4perl's initialization can also be instructed to install a signal handler, usually using the HUP signal. Make sure to use a different signal if you're using both of them at the same time.</p> <h3>How can I rotate a logfile with newsyslog?</h3>
<p>Here's a few things that need to be taken care of when using the popular log file rotating utility &quot;newsyslog&quot; (http://www.courtesan.com/newsyslog) with Log4perl's file appender in long-running processes.</p>
<p>For example, with a newsyslog configuration like</p>

<pre>    # newsyslog.conf
    /tmp/test.log 666  12  5  *  B
</pre>
<p>and a call to</p>

<pre>    # newsyslog -f /path/to/newsyslog.conf
</pre>
<p>&quot;newsyslog&quot; will take action if &quot;/tmp/test.log&quot; is larger than the specified 5K in size. It will move the current log file &quot;/tmp/test.log&quot; to &quot;/tmp/test.log.0&quot; and create a new and empty &quot;/tmp/test.log&quot; with the specified permissions (this is why &quot;newsyslog&quot; needs to run as root). An already existing &quot;/tmp/test.log.0&quot; would be moved to &quot;/tmp/test.log.1&quot;, &quot;/tmp/test.log.1&quot; to &quot;/tmp/test.log.2&quot;, and so forth, for every one of a max number of 12 archived logfiles that have been configured in &quot;newsyslog.conf&quot;.</p>
<p>Although a new file has been created, from Log4perl's appender's point of view, this situation is identical to the one described in the previous FAQ entry, labeled &quot;How can my file appender deal with disappearing log files&quot;.</p>
<p>To make sure that log messages are written to the new log file and not to an archived one or end up in nowhere land, the appender's &quot;recreate&quot; and &quot;recreate_check_interval&quot; have to be configured to deal with the 'disappearing' log file.</p>
<p>The situation gets interesting when &quot;newsyslog&quot;'s option to compress archived log files is enabled. This causes the original log file not to be moved, but to disappear. If the file appender isn't configured to recreate the logfile in this situation, log messages will actually be lost without warning. This also applies for the short time frame of &quot;recreate_check_interval&quot; seconds in between the recreator's file checks.</p>
<p>To make sure that no messages get lost, one option is to set the interval to</p>

<pre>    log4perl.appender.Logfile.recreate_check_interval = 0
</pre>
<p>However, this is fairly expensive. A better approach is to define a signal handler:</p>

<pre>    log4perl.appender.Logfile.recreate = 1
    log4perl.appender.Logfile.recreate_check_signal  = USR1
    log4perl.appender.Logfile.recreate_pid_write = /tmp/myappid
</pre>
<p>As a service for &quot;newsyslog&quot; users, Log4perl's file appender writes the current process ID to a PID file specified by the &quot;recreate_pid_write&quot; option. &quot;newsyslog&quot; then needs to be configured as in</p>

<pre>    # newsyslog.conf configuration for compressing archive files and
    # sending a signal to the Log4perl-enabled application
    /tmp/test.log 666  12  5  *  B /tmp/myappid 30
</pre>
<p>to send the defined signal (30, which is USR1 on FreeBSD) to the application process at rotation time. Note that the signal number is different on Linux, where USR1 denotes as 10. Check &quot;man signal&quot; for details.</p> <h3>How can a process under user id A log to a file under user id B?</h3>
<p>This scenario often occurs in configurations where processes run under various user IDs but need to write to a log file under a fixed, but different user id.</p>
<p>With a traditional file appender, the log file will probably be created under one user's id and appended to under a different user's id. With a typical umask of 0002, the file will be created with -rw-rw-r-- permissions. If a user who's not in the first user's group subsequently appends to the log file, it will fail because of a permission problem.</p>
<p>Two potential solutions come to mind:</p>
<ul> <li>Creating the file with a umask of 0000 will allow all users to append to the log file. Log4perl's file appender &quot;Log::Log4perl::Appender::File&quot; has an &quot;umask&quot; option that can be set to support this:  <pre>    log4perl.appender.File = Log::Log4perl::Appender::File
    log4perl.appender.File.umask = sub { 0000 };
    </pre> <p>This way, the log file will be created with -rw-rw-rw- permissions and therefore has world write permissions. This might open up the logfile for unwanted manipulations by arbitrary users, though.</p> </li> <li>Running the process under an effective user id of &quot;root&quot; will allow it to write to the log file, no matter who started the process. However, this is not a good idea, because of security concerns.</li>
</ul>
<p>Luckily, under Unix, there's the syslog daemon which runs as root and takes log requests from user processes over a socket and writes them to log files as configured in &quot;/etc/syslog.conf&quot;.</p>
<p>By modifying &quot;/etc/syslog.conf&quot; and HUPing the syslog daemon, you can configure new log files:</p>

<pre>    # /etc/syslog.conf
    ...
    user.* /some/path/file.log
</pre>
<p>Using the &quot;Log::Dispatch::Syslog&quot; appender, which comes with the &quot;Log::Log4perl&quot; distribution, you can then send messages via syslog:</p>

<pre>    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;init(\&lt;&lt;EOT);
        log4perl.logger = DEBUG, app
        log4perl.appender.app=Log::Dispatch::Syslog
        log4perl.appender.app.Facility=user
        log4perl.appender.app.layout=SimpleLayout
    EOT
        # Writes to /some/path/file.log
    ERROR &quot;Message!&quot;;
</pre>
<p>This way, the syslog daemon will solve the permission problem.</p>
<p>Note that while it is possible to use <b>syslog()</b> without Log4perl (syslog supports log levels, too), traditional syslog setups have a significant drawback.</p>
<p>Without Log4perl's ability to activate logging in only specific parts of a system, complex systems will trigger log events all over the place and slow down execution to a crawl at high debug levels.</p>
<p>Remote-controlling logging in the hierarchical parts of an application via Log4perl's categories is one of its most distinguished features. It allows for enabling high debug levels in specified areas without noticeable performance impact.</p> <h3>I want to use UTC instead of the local time!</h3>
<p>If a layout defines a date, Log::Log4perl uses local time to populate it. If you want UTC instead, set</p>

<pre>    log4perl.utcDateTimes = 1
</pre>
<p>in your configuration. Alternatively, you can set</p>

<pre>    $Log::Log4perl::DateFormat::GMTIME = 1;
</pre>
<p>in your program before the first log statement.</p> <h3>Can Log4perl intercept messages written to a filehandle?</h3>
<p>You have a function that prints to a filehandle. You want to tie into that filehandle and forward all arriving messages to a Log4perl logger.</p>
<p>First, let's write a package that ties a file handle and forwards it to a Log4perl logger:</p>

<pre>    package FileHandleLogger;
    use Log::Log4perl qw(:levels get_logger);
    sub TIEHANDLE {
       my($class, %options) = @_;
       my $self = {
           level    =&gt; $DEBUG,
           category =&gt; '',
           %options
       };
       $self-&gt;{logger} = get_logger($self-&gt;{category}),
       bless $self, $class;
    }
    sub PRINT {
        my($self, @rest) = @_;
        $Log::Log4perl::caller_depth++;
        $self-&gt;{logger}-&gt;log($self-&gt;{level}, @rest);
        $Log::Log4perl::caller_depth--;
    }
    sub PRINTF {
        my($self, $fmt, @rest) = @_;
        $Log::Log4perl::caller_depth++;
        $self-&gt;PRINT(sprintf($fmt, @rest));
        $Log::Log4perl::caller_depth--;
    }
    1;
</pre>
<p>Now, if you have a function like</p>

<pre>    sub function_printing_to_fh {
        my($fh) = @_;
        printf $fh &quot;Hi there!\n&quot;;
    }
</pre>
<p>which takes a filehandle and prints something to it, it can be used with Log4perl:</p>

<pre>    use Log::Log4perl qw(:easy);
    usa FileHandleLogger;
    Log::Log4perl-&gt;easy_init($DEBUG);
    tie *SOMEHANDLE, 'FileHandleLogger' or
        die &quot;tie failed ($!)&quot;;
    function_printing_to_fh(*SOMEHANDLE);
        # prints &quot;2007/03/22 21:43:30 Hi there!&quot;
</pre>
<p>If you want, you can even specify a different log level or category:</p>

<pre>    tie *SOMEHANDLE, 'FileHandleLogger',
        level =&gt; $INFO, category =&gt; &quot;Foo::Bar&quot; or die &quot;tie failed ($!)&quot;;
</pre> <h3>I want multiline messages rendered line-by-line!</h3>
<p>With the standard &quot;PatternLayout&quot;, if you send a multiline message to an appender as in</p>

<pre>    use Log::Log4perl qw(:easy);
    Log
</pre>
<p>it gets rendered this way:</p>

<pre>    2007/04/04 23:23:39 multi
    line
    message
</pre>
<p>If you want each line to be rendered separately according to the layout use &quot;Log::Log4perl::Layout::PatternLayout::Multiline&quot;:</p>

<pre>    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;init(\&lt;&lt;EOT);
      log4perl.category         = DEBUG, Screen
      log4perl.appender.Screen = Log::Log4perl::Appender::Screen
      log4perl.appender.Screen.layout = \\
        Log::Log4perl::Layout::PatternLayout::Multiline
      log4perl.appender.Screen.layout.ConversionPattern = %d %m %n
    EOT
    DEBUG &quot;some\nmultiline\nmessage&quot;;
</pre>
<p>and you'll get</p>

<pre>    2007/04/04 23:23:39 some
    2007/04/04 23:23:39 multiline
    2007/04/04 23:23:39 message
</pre>
<p>instead.</p> <h3>I'm on Windows and I'm getting all these 'redefined' messages!</h3>
<p>If you're on Windows and are getting warning messages like</p>

<pre>  Constant subroutine Log::Log4perl::_INTERNAL_DEBUG redefined at
    C:/Programme/Perl/lib/constant.pm line 103.
  Subroutine import redefined at
    C:/Programme/Perl/site/lib/Log/Log4Perl.pm line 69.
  Subroutine initialized redefined at
    C:/Programme/Perl/site/lib/Log/Log4Perl.pm line 207.
</pre>
<p>then chances are that you're using 'Log::Log4Perl' (wrong uppercase P) instead of the correct 'Log::Log4perl'. Perl on Windows doesn't handle this error well and spits out a slew of confusing warning messages. But now you know, just use the correct module name and you'll be fine.</p> <h3>Log4perl complains that no initialization happened during shutdown!</h3>
<p>If you're using Log4perl log commands in DESTROY methods of your objects, you might see confusing messages like</p>

<pre>    Log4perl: Seems like no initialization happened. Forgot to call init()?
    Use of uninitialized value in subroutine entry at
    /home/y/lib/perl5/site_perl/5.6.1/Log/Log4perl.pm line 134 during global
    destruction. (in cleanup) Undefined subroutine &amp;main:: called at
    /home/y/lib/perl5/site_perl/5.6.1/Log/Log4perl.pm line 134 during global
    destruction.
</pre>
<p>when the program shuts down. What's going on?</p>
<p>This phenomenon happens if you have circular references in your objects, which perl can't clean up when an object goes out of scope but waits until global destruction instead. At this time, however, Log4perl has already shut down, so you can't use it anymore.</p>
<p>For example, here's a simple class which uses a logger in its DESTROY method:</p>

<pre>    package A;
    use Log::Log4perl qw(:easy);
    sub new { bless {}, shift }
    sub DESTROY { DEBUG &quot;Waaah!&quot;; }
</pre>
<p>Now, if the main program creates a self-referencing object, like in</p>

<pre>    package main;
    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;easy_init($DEBUG);
    my $a = A-&gt;new();
    $a-&gt;{selfref} = $a;
</pre>
<p>then you'll see the error message shown above during global destruction. How to tackle this problem?</p>
<p>First, you should clean up your circular references before global destruction. They will not only cause objects to be destroyed in an order that's hard to predict, but also eat up memory until the program shuts down.</p>
<p>So, the program above could easily be fixed by putting</p>

<pre>    $a-&gt;{selfref} = undef;
</pre>
<p>at the end or in an END handler. If that's hard to do, use weak references:</p>

<pre>    package main;
    use Scalar::Util qw(weaken);
    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;easy_init($DEBUG);
    my $a = A-&gt;new();
    $a-&gt;{selfref} = weaken $a;
</pre>
<p>This allows perl to clean up the circular reference when the object goes out of scope, and doesn't wait until global destruction.</p> <h3>How can I access POE heap values from Log4perl's layout?</h3>
<p>POE is a framework for creating multitasked applications running in a single process and a single thread. POE's threads equivalents are 'sessions' and since they run quasi-simultaneously, you can't use Log4perl's global NDC/MDC to hold session-specific data.</p>
<p>However, POE already maintains a data store for every session. It is called 'heap' and is just a hash storing session-specific data in key-value pairs. To access this per-session heap data from a Log4perl layout, define a custom cspec and reference it with the newly defined pattern in the layout:</p>

<pre>    use strict;
    use POE;
    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;init( \ q{
        log4perl.logger = DEBUG, Screen
        log4perl.appender.Screen = Log::Log4perl::Appender::Screen
        log4perl.appender.Screen.layout = PatternLayout
        log4perl.appender.Screen.layout.ConversionPattern = %U %m%n
        log4perl.PatternLayout.cspec.U = \
            sub { POE::Kernel-&gt;get_active_session-&gt;get_heap()-&gt;{ user } }
    } );
    for (qw( Huey Lewey Dewey )) {
        POE::Session-&gt;create(
            inline_states =&gt; {
                _start    =&gt; sub {
                    $_[HEAP]-&gt;{user} = $_;
                    POE::Kernel-&gt;yield('hello');
                },
                hello     =&gt; sub {
                    DEBUG &quot;I'm here now&quot;;
                }
            }
        );
    }
    POE::Kernel-&gt;run();
    exit;
</pre>
<p>The code snippet above defines a new layout placeholder (called 'cspec' in Log4perl) %U which calls a subroutine, retrieves the active session, gets its heap and looks up the entry specified ('user').</p>
<p>Starting with Log::Log4perl 1.20, cspecs also support parameters in curly braces, so you can say</p>

<pre>    log4perl.appender.Screen.layout.ConversionPattern = %U{user} %U{id} %m%n
    log4perl.PatternLayout.cspec.U = \
            sub { POE::Kernel-&gt;get_active_session-&gt; \
                  get_heap()-&gt;{ $_[0]-&gt;{curlies} } }
</pre>
<p>and print the POE session heap entries 'user' and 'id' with every logged message. For more details on cpecs, read the PatternLayout manual.</p> <h3>I want to print something unconditionally!</h3>
<p>Sometimes it's a script that's supposed to log messages regardless if Log4perl has been initialized or not. Or there's a logging statement that's not going to be suppressed under any circumstances -- many people want to have the final word, make the executive decision, because it seems like the only logical choice.</p>
<p>But think about it: First off, if a messages is supposed to be printed, where is it supposed to end up at? STDOUT? STDERR? And are you sure you want to set in stone that this message needs to be printed, while someone else might find it annoying and wants to get rid of it?</p>
<p>The truth is, there's always going to be someone who wants to log a messages at all cost, but also another person who wants to suppress it with equal vigilance. There's no good way to serve these two conflicting desires, someone will always want to win at the cost of leaving the other party disappointed.</p>
<p>So, the best Log4perl offers is the ALWAYS level for a message that even fires if the system log level is set to $OFF:</p>

<pre>    use Log::Log4perl qw(:easy);
    Log::Log4perl-&gt;easy_init( $OFF );
    ALWAYS &quot;This gets logged always. Well, almost always&quot;;
</pre>
<p>The logger won't fire, though, if Log4perl hasn't been initialized or if someone defines a custom log hurdle that's higher than $OFF.</p>
<p>Bottom line: Leave the setting of the logging level to the initial Perl script -- let their owners decided what they want, no matter how tempting it may be to decide it for them.</p> <h3>Why doesn't my END handler remove my log file on Win32?</h3>
<p>If you have code like</p>

<pre>    use Log::Log4perl qw( :easy );
    Log::Log4perl-&gt;easy_init( { level =&gt; $DEBUG, file =&gt; &quot;my.log&quot; } );
    END { unlink &quot;my.log&quot; or die };
</pre>
<p>then you might be in for a surprise when you're running it on Windows, because the &quot;unlink()&quot; call in the END handler will complain that the file is still in use.</p>
<p>What happens in Perl if you have something like</p>

<pre>    END { print &quot;first end in main\n&quot;; }
    use Module;
    END { print &quot;second end in main\n&quot;; }
</pre>
<p>and</p>

<pre>    package Module;
    END { print &quot;end in module\n&quot;; }
    1;
</pre>
<p>is that you get</p>

<pre>    second end in main
    end in module
    first end in main
</pre>
<p>because perl stacks the END handlers in reverse order in which it encounters them in the compile phase.</p>
<p>Log4perl defines an END handler that cleans up left-over appenders (e.g. file appenders which still hold files open), because those appenders have circular references and therefore aren't cleaned up otherwise.</p>
<p>Now if you define an END handler after &quot;use Log::Log4perl&quot;, it'll trigger before Log4perl gets a chance to clean up, which isn't a problem on Unix where you can delete a file even if some process has a handle to it open, but it's a problem on Win32, where the OS won't let you do that.</p>
<p>The solution is easy, just place the END handler <i>before</i> Log4perl gets loaded, like in</p>

<pre>    END { unlink &quot;my.log&quot; or die };
    use Log::Log4perl qw( :easy );
    Log::Log4perl-&gt;easy_init( { level =&gt; $DEBUG, file =&gt; &quot;my.log&quot; } );
</pre>
<p>which will call the END handlers in the intended order.</p> <h2>SEE ALSO</h2>
<p>Log::Log4perl</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
