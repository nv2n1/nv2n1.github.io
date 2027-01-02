---
title: "Log::Handler(3)"
name: "log-handler"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler/"
description: "Log::Handler – Log messages to several outputs."
---

<p>Log::Handler – Log messages to several outputs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        file =&gt; {
            filename =&gt; "file.log",
            maxlevel =&gt; "debug",
            minlevel =&gt; "warning",
        }
    );
    $log-&gt;warning("message");</code></pre><p>Or</p><pre><code>    use Log::Handler;
    my $log = Log::Handler-&gt;new(
        screen =&gt; {
            log_to   =&gt; "STDOUT",
            maxlevel =&gt; "debug",
            minlevel =&gt; "debug",
            message_layout =&gt; "%T [%L] %m (%C)",
        },
        screen =&gt; {
            log_to   =&gt; "STDOUT",
            maxlevel =&gt; "info",
            minlevel =&gt; "notice",
        },
        screen =&gt; {
            log_to   =&gt; "STDERR",
            maxlevel =&gt; "warning",
            minlevel =&gt; "emergency",
        },
    );</code></pre><p>Or</p><pre><code>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;config( config =&gt; "logger.conf" );
    # and maybe later
    $log-&gt;reload( config =&gt; "logger.conf" );</code></pre><p>Or</p><pre><code>    # create a application wide logger
    package MyApp;
    use Log::Handler;
    my $log = Log::Handler-&gt;create_logger("myapp");
    $log-&gt;add(screen =&gt; { maxlevel =&gt; "info" });
    $log-&gt;info("info message");
    # get logger with get_logger()
    package MyApp::Admin;
    use Log::Handler;
    my $log = Log::Handler-&gt;get_logger("myapp");
    $log-&gt;info("info message from MyApp::Admin");</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Log::Handler&quot; is a object oriented handler for logging, tracing and debugging. It is very easy to use and provides a simple interface for multiple output objects with lots of configuration parameters. You can easily filter the amount of logged information on a per-output base, define priorities, create patterns to format the messages and reload the complete logging machine.</p>
<p>See the documentation for details.</p> <h2>IMPORTANT NOTES</h2>
<p>Note that the default for option &quot;newline&quot; is now set to TRUE and newlines will be appended automatically to each message if no newline exists.</p>
<p>A long time I thought about this serious change and have come to the decision to change it.</p>
<p>The default for option &quot;mode&quot; from Log::Handler::Output::File is now &quot;append&quot; and not &quot;excl&quot; anymore.</p>
<p>The methods &quot;reload()&quot; and &quot;validate()&quot; are new since version 0.62. I tested it with Screen.pm, File.pm and DBI.pm and it runs fine. If you find bugs then open a bug report please :-)</p> <h2>LOG LEVELS</h2>
<p>There are eigth levels available:</p>

<pre>    7   debug
    6   info
    5   notice
    4   warning, warn
    3   error, err
    2   critical, crit
    1   alert
    0   emergency, emerg
</pre>
<p>&quot;debug&quot; is the highest and &quot;emergency&quot; is the lowest level.</p>
<p>Level &quot;debug&quot; is the highest level because it basically says to log every peep.</p> <h2>LOG LEVEL METHODS</h2> <h3>Level methods</h3>
<dl> 
<dt><b></b><b>debug()</b><b></b></dt> 
 
<dt><b></b><b>info()</b><b></b></dt> 
 
<dt><b></b><b>notice()</b><b></b></dt> 
 
<dt><b></b><b>warning()</b><b></b>, <b></b><b>warn()</b><b></b></dt> 
 
<dt><b></b><b>error()</b><b></b>, <b></b><b>err()</b><b></b></dt> 
 
<dt><b></b><b>critical()</b><b></b>, <b></b><b>crit()</b><b></b></dt> 
 
<dt><b></b><b>alert()</b><b></b></dt> 
 
<dt><b></b><b>emergency()</b><b></b>, <b></b><b>emerg()</b><b></b></dt> 

</dl>
<p>The call of a log level method is very simple:</p>

<pre>    $log-&gt;info(&quot;Hello World! How are you?&quot;);
</pre>
<p>Or maybe:</p>

<pre>    $log-&gt;info(&quot;Hello World!&quot;, &quot;How are you?&quot;);
</pre>
<p>Both calls would log - if level INFO is active:</p>

<pre>    Feb 01 12:56:31 [INFO] Hello World! How are you?
</pre> <h3>is_* methods</h3>
<dl> 
<dt><b></b><b>is_debug()</b><b></b></dt> 
 
<dt><b></b><b>is_info()</b><b></b></dt> 
 
<dt><b></b><b>is_notice()</b><b></b></dt> 
 
<dt><b></b><b>is_warning()</b><b></b>, <b></b><b>is_warn()</b><b></b></dt> 
 
<dt><b></b><b>is_error()</b><b></b>, <b></b><b>is_err()</b><b></b></dt> 
 
<dt><b></b><b>is_critical()</b><b></b>, <b></b><b>is_crit()</b><b></b></dt> 
 
<dt><b></b><b>is_alert()</b><b></b></dt> 
 
<dt><b></b><b>is_emergency()</b><b></b>, <b></b><b>is_emerg()</b><b></b></dt> 

</dl>
<p>These twelve methods could be very useful if you want to kwow if the current level would log the message. All methods returns TRUE if the current set of &quot;minlevel&quot; and &quot;maxlevel&quot; would log the message and FALSE if not.</p> <h2>SPECIAL LOG METHODS</h2>
<dl> 
<dt><b>fatal</b>, <b>is_fatal</b></dt> 
 
<dt><b>trace</b></dt> 
 
<dt><b>dump</b></dt> 
 
<dt><b>die</b></dt> 
 
<dt><b>log</b></dt> 

</dl>
<p>For a full list take a look into the documentation of Log::Handler::Levels.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Call &quot;new()&quot; to create a new log handler object.</p>

<pre>    my $log = Log::Handler-&gt;new();
</pre> <h3><b>add()</b></h3>
<p>Call &quot;add()&quot; to add a new output object.</p>
<p>The method expects 2 parts of options; the options for the handler and the options for the output module you want to use. The output modules got it's own documentation for all options.</p>
<p>Example:</p>

<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        # Add &quot;file output&quot;
        file =&gt; {
            # handler options (see Log::Handler)
            timeformat      =&gt; &quot;%Y/%m/%d %H:%M:%S&quot;,
            message_layout  =&gt; &quot;%T [%L] %S: %m&quot;,
            maxlevel        =&gt; &quot;debug&quot;,
            minlevel        =&gt; &quot;emergency&quot;,
            die_on_errors   =&gt; 1,
            debug_trace     =&gt; 0,
            debug_mode      =&gt; 2,
            debug_skip      =&gt; 0,
            # file options (see Log::Handler::Output::File)
            filename        =&gt; &quot;file.log&quot;,
            filelock        =&gt; 1,
            fileopen        =&gt; 1,
            reopen          =&gt; 1,
            autoflush       =&gt; 1,
            permissions     =&gt; &quot;0660&quot;,
            utf8            =&gt; 1,
        }
    );
</pre>
<p>Take a look to Log::Handler::Examples for more examples.</p>
<p>The following options are possible for the handler:</p>
<dl> 
<dt><b>maxlevel</b> and <b>minlevel</b></dt> 
<dd>With these options it's possible to set the log levels for your program. <p>Example:</p>  <pre>    maxlevel =&gt; &quot;error&quot;
    minlevel =&gt; &quot;emergency&quot;
    # or
    maxlevel =&gt; &quot;err&quot;
    minlevel =&gt; &quot;emerg&quot;
    # or
    maxlevel =&gt; 3
    minlevel =&gt; 0
    </pre> <p>It's possible to set the log level as string or as number. The default setting for &quot;maxlevel&quot; is &quot;warning&quot; and the default setting for &quot;minlevel&quot; is &quot;emergency&quot;.</p> <p>Example: If &quot;maxlevel&quot; is set to &quot;warning&quot; and &quot;minlevel&quot; to &quot;emergency&quot; then the levels &quot;warning&quot;, &quot;error&quot;, &quot;critical&quot;, &quot;alert&quot; and &quot;emergency&quot; would be logged.</p> <p>You can set both to 8 or &quot;nothing&quot; if you want to disable the logging machine.</p> </dd> 
<dt><b>timeformat</b></dt> 
<dd>The option &quot;timeformat&quot; is used to set the format for the placeholder %T. The string is converted with &quot;POSIX::strftime&quot;. The default format is set to &quot;%b %d %H:%M:%S&quot; and looks like  <pre>    Feb 01 12:56:31
    </pre> <p>If you would set the format to &quot;%Y/%m/%d %H:%M:%S&quot; it would looks like</p>  <pre>    2007/02/01 12:56:31
    </pre> </dd> 
<dt><b>dateformat</b></dt> 
<dd>This options works like &quot;timeformat&quot;. You can set a format that is used for the placeholder %D. It's just useful if you want to split the date and time:  <pre>    $log-&gt;add(file =&gt; {
        filename       =&gt; &quot;file.log&quot;,
        dateformat     =&gt; &quot;%Y-%m-%d&quot;,
        timeformat     =&gt; &quot;%H:%M:%S&quot;,
        message_layout =&gt; &quot;%D %T %L %m&quot;,
    });
    $log-&gt;error(&quot;an error here&quot;);
    </pre> <p>This looks like</p>  <pre>    2007-02-01 12:56:31 ERROR an error here
    </pre> <p>This option is not used by default.</p> </dd> 
<dt><b>newline</b></dt> 
<dd>&quot;newline&quot; is a very helpful option. It let the logger appends a newline to the message if a newline doesn't exist.  <pre>    0 - do nothing
    1 - append a newline if not exist (default)
    </pre> <p>Example:</p>  <pre>    $log-&gt;add(
        screen =&gt; {
            newline  =&gt; 1,
            maxlevel =&gt; &quot;info&quot;,
        }
    );
    $log-&gt;info(&quot;message\n&quot;);
    $log-&gt;info(&quot;message&quot;);
    </pre> <p>In both cases the message would be logged with a newline at the end.</p> </dd> 
<dt><b>message_layout</b></dt> 
<dd>With this option it's possible to create your own message layout with different placeholders in &quot;printf()&quot; style. The available placeholders are:  <pre>    %L   Log level
    %T   Time or full timestamp (option timeformat)
    %D   Date (option dateformat)
    %P   PID
    %H   Hostname
    %U   User name
    %G   Group name
    %N   Newline
    %S   Program name
    %C   Caller - filename and line number
    %p   Caller - package name
    %f   Caller - file name
    %l   Caller - line number
    %s   Caller - subroutine name
    %r   Runtime in seconds since program start
    %t   Time measurement - replaced with the time since the last call of $log-&gt;$level
    %m   Message
    %%   Percent
    </pre> <p>The default message layout is set to &quot;%T [%L] %m&quot;.</p> <p>As example the following code</p>  <pre>    $log-&gt;alert(&quot;foo bar&quot;);
    </pre> <p>would log</p>  <pre>    Feb 01 12:56:31 [ALERT] foo bar
    </pre> <p>If you set &quot;message_layout&quot; to</p>  <pre>    message_layout =&gt; &quot;%T foo %L bar %m (%C)&quot;
    </pre> <p>and call</p>  <pre>    $log-&gt;info(&quot;baz&quot;);
    </pre> <p>then it would log</p>  <pre>    Feb 01 12:56:31 foo INFO bar baz (script.pl, line 40)
    </pre> <p>Traces will be appended after the complete message.</p> <p>You can create your own placeholders with the method &quot;set_pattern()&quot;.</p> </dd> 
<dt><b>message_pattern</b></dt> 
<dd>This option is just useful if you want to forward messages to output modules that needs the parts of a message as a hash reference - as example Log::Handler::Output::Forward, Log::Handler::Output::DBI or Log::Handler::Output::Screen. <p>The option expects a list of placeholders:</p>  <pre>    # as a array reference
    message_pattern =&gt; [ qw/%T %L %H %m/ ]
    # or as a string
    message_pattern =&gt; &quot;%T %L %H %m&quot;
    </pre> <p>The patterns will be replaced with real names as hash keys.</p>  <pre>    %L   level
    %T   time
    %D   date
    %P   pid
    %H   hostname
    %U   user
    %G   group
    %N   newline
    %r   runtime
    %C   caller
    %p   package
    %f   filename
    %l   line
    %s   subroutine
    %S   progname
    %t   mtime
    %m   message
    </pre> <p>Here a full code example:</p>  <pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(forward =&gt; {
        forward_to      =&gt; \&amp;my_func,
        message_pattern =&gt; [ qw/%T %L %H %m/ ],
        message_layout  =&gt; &quot;%m&quot;,
        maxlevel        =&gt; &quot;info&quot;,
    });
    $log-&gt;info(&quot;a forwarded message&quot;);
    # now you can access it
    sub my_func {
        my $msg = shift;
        print &quot;Timestamp: $msg-&gt;{time}\n&quot;;
        print &quot;Level:     $msg-&gt;{level}\n&quot;;
        print &quot;Hostname:  $msg-&gt;{hostname}\n&quot;;
        print &quot;Message:   $msg-&gt;{message}\n&quot;;
    }
    </pre> </dd> 
<dt><b>prepare_message</b></dt> 
<dd>&quot;prepare_message&quot; is useful if you want to do something with the message before it will be logged... maybe you want to create your own layout because message_layout doesn't meet your claim.  <pre>    $log-&gt;add(
        screen =&gt; {
            newline =&gt; 1,
            message_layout  =&gt; &quot;%m (%t)&quot;,
            message_pattern =&gt; [ qw/%T %L %H %m/ ],
            prepare_message =&gt; \&amp;format,
        }
    );
    $log-&gt;error(&quot;foo&quot;);
    $log-&gt;error(&quot;bar&quot;);
    $log-&gt;error(&quot;baz&quot;);
    sub format {
        my $m = shift;
        $m-&gt;{message} = sprintf(&quot;%-20s %-20s %-20s %s&quot;,
            $m-&gt;{time}, $m-&gt;{level}, $m-&gt;{hostname}, $m-&gt;{message});
    }
    </pre> <p>The output looks like</p>  <pre>    Mar 08 15:14:20      ERROR                h1434036             foo (0.039694)
    Mar 08 15:14:20      ERROR                h1434036             bar (0.000510)
    Mar 08 15:14:20      ERROR                h1434036             baz (0.000274)
    </pre> </dd> 
<dt><b>priority</b></dt> 
<dd>With this option you can set the priority of your output objects. This means that messages will be logged at first to the outputs with a higher priority. If this option is not set then the default priority begins with 10 and will be increased +1 with each output. Example: <p>We add a output with no priority</p>  <pre>    $log-&gt;add(file =&gt; { filename =&gt; &quot;file1.log&quot; });
    </pre> <p>This output gets the priority of 10. Now we add another output</p>  <pre>    $log-&gt;add(file =&gt; { filename =&gt; &quot;file2.log&quot; });
    </pre> <p>This output gets the priority of 11... and so on.</p> <p>Messages would be logged at first to the output with the priority of 10 and then to the output with the priority of 11. Now you can add another output and set the priority to 1.</p>  <pre>    $log-&gt;add(screen =&gt; { dump =&gt; 1, priority =&gt; 1 });
    </pre> <p>Messages would be logged now at first to the screen.</p> </dd> 
<dt><b>die_on_errors</b></dt> 
<dd>Set &quot;die_on_errors&quot; to 0 if you don't want that the handler dies on failed write operations.  <pre>    0 - to disable it
    1 - to enable it
    </pre> <p>If you set &quot;die_on_errors&quot; to 0 then you have to control it yourself.</p>  <pre>    $log-&gt;info(&quot;info message&quot;) or die $log-&gt;errstr();
    # or Log::Handler-&gt;errstr()
    # or Log::Handler::errstr()
    # or $Log::Handler::ERRSTR
    </pre> </dd> 
<dt><b>remove_on_reload</b></dt> 
<dd>This option is set to 1 by default. <p>Take a look to the description of the method &quot;reload&quot; for more information about this option.</p> </dd> 
<dt><b>filter_message</b></dt> 
<dd>With this option it's possible to set a filter. If the filter is set then only messages will be logged that match the filter. You can pass a regexp, a code reference or a simple string. Example:  <pre>    $log-&gt;add(file =&gt; {
        filename =&gt; &quot;file.log&quot;,
        maxlevel =&gt; 6,
        filter_message =&gt; qr/log this/,
        # or
        # filter_message =&gt; &quot;log this&quot;,
        # filter_message =&gt; '^log only this$',
    });
    $log-&gt;info(&quot;log this&quot;);
    $log-&gt;info(&quot;but not that&quot;);
    </pre> <p>If you pass your own code then you have to check the message yourself.</p>  <pre>    $log-&gt;add(file =&gt; {
        filename =&gt; &quot;file.log&quot;,
        maxlevel =&gt; 6,
        filter_message =&gt; \&amp;my_filter
    });
    # return TRUE if you want to log the message, FALSE if not
    sub my_filter {
        my $msg = shift;
        $msg-&gt;{message} =~ /your filter/;
    }
    </pre> <p>It's also possible to define a simple condition with matches. Just pass a hash reference with the options &quot;matchN&quot; and &quot;condition&quot;. Example:</p>  <pre>    $log-&gt;add(file =&gt; {
        filename =&gt; &quot;file.log&quot;,
        maxlevel =&gt; 6,
        filter_message =&gt; {
            match1    =&gt; &quot;log this&quot;,
            match2    =&gt; qr/with that/,
            match3    =&gt; &quot;(?:or this|or that)&quot;,
            condition =&gt; &quot;(match1 &amp;&amp; match2) || match3&quot;,
        }
    });
    </pre> <p>NOTE that re-eval in regexes is not valid! Something like</p>  <pre>    match1 =&gt; '(?{unlink(&quot;file.txt&quot;)})'
    </pre> <p>would cause an error!</p> </dd> 
<dt><b>skip_message</b></dt> 
<dd>This is the opposite of option &quot;filter_message&quot;, but it's only possible to set a simple string or regular expression.  <pre>    $log-&gt;add(file =&gt; {
        filename =&gt; &quot;file.log&quot;,
        maxlevel =&gt; 6,
        skip =&gt; '^do not log this.+$'
    });
    </pre> </dd> 
<dt><b>category</b></dt> 
<dd>The parameter &quot;category&quot; works like &quot;filter_caller&quot; but is much easier to configure. You can set a comma separated list of modules. As example if you would set the category to  <pre>    category =&gt; &quot;MyApp::User&quot;
    </pre> <p>then all messages of MyApp::User and the submodules would be logged.</p> <p>Example:</p>  <pre>    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        screen =&gt; {
            maxlevel =&gt; &quot;info&quot;,
            category =&gt; &quot;MyApp::User, MyApp::Session&quot;
        }
    );
    package MyApp;
    $log-&gt;info(__PACKAGE__);
    package MyApp::Products;
    $log-&gt;info(__PACKAGE__);
    package MyApp::User;
    $log-&gt;info(__PACKAGE__);
    package MyApp::Users;
    $log-&gt;info(__PACKAGE__);
    package MyApp::User::Settings;
    $log-&gt;info(__PACKAGE__);
    package MyApp::Session;
    $log-&gt;info(__PACKAGE__);
    package MyApp::Session::Settings;
    $log-&gt;info(__PACKAGE__);
    </pre> <p>The messages of &quot;MyApp&quot; and &quot;MyApp::Products&quot; would not be logged.</p> <p>The usage of categories is much faster than to filter by caller.</p> </dd> 
<dt><b>filter_caller</b></dt> 
<dd>You can use this option to set a package name. Only messages from this packages will be logged. <p>Example:</p>  <pre>    my $log = Log::Handler-&gt;new();
    $log-&gt;add(screen =&gt; {
        maxlevel =&gt; &quot;info&quot;,
        filter_caller  =&gt; qr/^Foo::Bar\z/,
        # or
        # filter_caller =&gt; &quot;^Foo::Bar\z&quot;,
    });
    package Foo::Bar;
    $log-&gt;info(&quot;log this&quot;);
    package Foo::Baz;
    $log-&gt;info(&quot;but not that&quot;);
    1;
    </pre> <p>This would only log the message from the package &quot;Foo::Bar&quot;.</p> </dd> 
<dt><b>except_caller</b></dt> 
<dd>This option is just the opposite of &quot;filter_caller&quot;. <p>If you want to log messages from all callers but &quot;Foo::Bar&quot;:</p>  <pre>    except_caller =&gt; qr/^Foo::Bar\z/
    </pre> </dd> 
<dt><b>alias</b></dt> 
<dd>You can set an alias if you want to get the output object later. Example:  <pre>    my $log = Log::Handler-&gt;new();
    $log-&gt;add(screen =&gt; {
        maxlevel =&gt; 7,
        alias    =&gt; &quot;screen-out&quot;,
    });
    my $screen = $log-&gt;output(&quot;screen-out&quot;);
    $screen-&gt;log(message =&gt; &quot;foo&quot;);
    # or in one step
    $log-&gt;output(&quot;screen-out&quot;)-&gt;log(message =&gt; &quot;foo&quot;);
    </pre> </dd> 
<dt><b>debug_trace</b></dt> 
<dd>You can activate a debugger that writes &quot;caller()&quot; information about each active log level. The debugger is logging all defined values except &quot;hints&quot; and &quot;bitmask&quot;. Set &quot;debug_trace&quot; to 1 to activate the debugger. The debugger is set to 0 by default.</dd> 
<dt><b>debug_mode</b></dt> 
<dd>There are two debug modes: <b>line</b>(1) and <b>block</b>(2) mode. The default mode is 1. <p>The line mode looks like this:</p>  <pre>    use strict;
    use warnings;
    use Log::Handler;
    my $log = Log::Handler-&gt;new()
    $log-&gt;add(file =&gt; {
        filename    =&gt; &quot;*STDOUT&quot;,
        maxlevel    =&gt; &quot;debug&quot;,
        debug_trace =&gt; 1,
        debug_mode  =&gt; 1
    });
    sub test1 { $log-&gt;warning() }
    sub test2 { &amp;test1; }
    &amp;test2;
    </pre> <p>Output:</p>  <pre>    Apr 26 12:54:11 [WARNING]
       CALL(4): package(main) filename(./trace.pl) line(15) subroutine(main::test2) hasargs(0)
       CALL(3): package(main) filename(./trace.pl) line(13) subroutine(main::test1) hasargs(0)
       CALL(2): package(main) filename(./trace.pl) line(12) subroutine(Log::Handler::__ANON__) hasargs(1)
       CALL(1): package(Log::Handler) filename(/usr/local/share/perl/5.8.8/Log/Handler.pm) line(713) subroutine(Log::Handler::_write) hasargs(1)
       CALL(0): package(Log::Handler) filename(/usr/local/share/perl/5.8.8/Log/Handler.pm) line(1022) subroutine(Devel::Backtrace::new) hasargs(1) wantarray(0)
    </pre> <p>The same code example but the debugger in block mode would looks like this:</p>  <pre>       debug_mode =&gt; 2
    </pre> <p>Output:</p>  <pre>   Apr 26 12:52:17 [DEBUG]
      CALL(4):
         package     main
         filename    ./trace.pl
         line        15
         subroutine  main::test2
         hasargs     0
      CALL(3):
         package     main
         filename    ./trace.pl
         line        13
         subroutine  main::test1
         hasargs     0
      CALL(2):
         package     main
         filename    ./trace.pl
         line        12
         subroutine  Log::Handler::__ANON__
         hasargs     1
      CALL(1):
         package     Log::Handler
         filename    /usr/local/share/perl/5.8.8/Log/Handler.pm
         line        681
         subroutine  Log::Handler::_write
         hasargs     1
      CALL(0):
         package     Log::Handler
         filename    /usr/local/share/perl/5.8.8/Log/Handler.pm
         line        990
         subroutine  Devel::Backtrace::new
         hasargs     1
         wantarray   0
    </pre> </dd> 
<dt><b>debug_skip</b></dt> 
<dd>This option let skip the &quot;caller()&quot; information the count of &quot;debug_skip&quot;.</dd>
</dl> <h3><b>output()</b></h3>
<p>Call &quot;output($alias)&quot; to get the output object that you added with the option &quot;alias&quot;.</p>
<p>It's possible to access a output directly:</p>

<pre>    $log-&gt;output($alias)-&gt;log(message =&gt; &quot;booo&quot;);
</pre>
<p>For more information take a look to the option &quot;alias&quot;.</p> <h3><b>flush()</b></h3>
<p>Call &quot;flush()&quot; if you want to send flush to all outputs that can flush.</p>
<p>Flush means to flush buffers and/or close and re-open outputs.</p>
<p>If you want to send it only to some outputs you can pass the aliases.</p>

<pre>    $log-&gt;flush(); # flush all
    $log-&gt;flush(&quot;foo&quot;, &quot;bar&quot;); # flush only foo and bar
</pre>
<p>If option &quot;die_on_errors&quot; is set to 0 then you can intercept errors with:</p>

<pre>    $log-&gt;flush or die $log-&gt;errstr;
</pre> <h3><b>errstr()</b></h3>
<p>Call &quot;errstr()&quot; if you want to get the last error message. This is useful if you set &quot;die_on_errors&quot; to 0 and the handler wouldn't die on failed write operations.</p>

<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(file =&gt; {
        filename      =&gt; &quot;file.log&quot;,
        maxlevel      =&gt; &quot;info&quot;,
        die_on_errors =&gt; 0,
    });
    $log-&gt;info(&quot;Hello World!&quot;) or die $log-&gt;errstr;
</pre>
<p>Or</p>

<pre>    unless ( $log-&gt;info(&quot;Hello World!&quot;) ) {
        $error_string = $log-&gt;errstr;
        # do something with $error_string
    }
</pre>
<p>The exception is that the handler dies in any case if the call of &quot;new()&quot; or &quot;add()&quot; fails because on missing or wrong settings!</p> <h3><b>config()</b></h3>
<p>With this method it's possible to load your output configuration from a file.</p>

<pre>    $log-&gt;config(config =&gt; &quot;file.conf&quot;);
</pre>
<p>Or</p>

<pre>    $log-&gt;config(config =&gt; {
        file =&gt; [
            {
                alias    =&gt; &quot;error_log&quot;,
                filename =&gt; &quot;error.log&quot;,
                maxlevel =&gt; &quot;warning&quot;,
                minlevel =&gt; &quot;emerg&quot;,
                priority =&gt; 1
            },
            {
                alias    =&gt; &quot;common_log&quot;,
                filename =&gt; &quot;common.log&quot;,
                maxlevel =&gt; &quot;info&quot;,
                minlevel =&gt; &quot;emerg&quot;,
                priority =&gt; 2
            },
        ],
        screen =&gt; {
            alias    =&gt; &quot;screen&quot;,
            maxlevel =&gt; &quot;debug&quot;,
            minlevel =&gt; &quot;emerg&quot;,
            log_to   =&gt; &quot;STDERR&quot;,
        },
    });
</pre>
<p>The key &quot;default&quot; is used here to define default parameters for all file outputs. All other keys (&quot;error_log&quot;, &quot;common_log&quot;) are used as aliases.</p>
<p>Take a look into the documentation of Log::Handler::Config for more information.</p> <h3><b>reload()</b></h3>
<p>With the method &quot;reload()&quot; it's possible to reload the logging machine. Just pass the complete new configuration for all outputs, it works exaclty like &quot;config()&quot;.</p>
<p>At first you should know that it's highly recommended to set a alias for each output. If you don't set a alias then the logger doesn't know which output-objects to reload. If a output-objects doesn't have a alias then the objects will be removed and the new configuration will be added.</p>
<p>Example:</p>
<p>logger.conf</p>

<pre>    &lt;file&gt;
        alias    = debug
        filename = debug.log
        maxlevel = debug
        minlevel = emerg
    &lt;/file&gt;
    &lt;file&gt;
        alias    = common
        filename = common.log
        maxlevel = info
        minlevel = emerg
    &lt;/file&gt;
</pre>
<p>Load the configuration</p>

<pre>    $log-&gt;config(config =&gt; &quot;logger.conf&quot;);
</pre>
<p>Now change the configuration in logger.conf</p>

<pre>    &lt;file&gt;
        alias    = common
        filename = common.log
        maxlevel = notice
        minlevel = emerg
    &lt;/file&gt;
    &lt;sendmail&gt;
        alias   = sendmail
        from    = bar@foo.example
        to      = foo@bar.example
        subject = your subject
    &lt;/sendmail&gt;
</pre>
<p>What happends now...</p>
<p>The file-output with the alias &quot;debug&quot; will be removed, the file-output with the alias &quot;common&quot; will be reloaded and the output with the alias &quot;sendmail&quot; will be added.</p>
<p>If you don't want that output-objects will be removed because they were added internal, then you can set the option &quot;remove_on_reload&quot; to 0.</p>
<p>Example:</p>

<pre>    $log-&gt;config(config =&gt; &quot;logger.conf&quot;);
    $log-&gt;add(
        forward =&gt; {
            forward_to =&gt; \&amp;my_func,
            remove_on_reload =&gt; 0,
        }
    );
</pre>
<p>The forward-output is not removed after a reload.</p> <h3><b>validate()</b></h3>
<p>The method &quot;validate()&quot; expects the same arguments like &quot;config()&quot; and &quot;reload()&quot;.</p>
<p>Maybe you want to validate your options before you pass them to &quot;config()&quot; or &quot;reload()&quot;.</p>
<p>Example:</p>

<pre>    my $log = Log::Handler-&gt;new();
    $log-&gt;config( config =&gt; \%config );
    # and maybe later
    if ( $log-&gt;validate( config =&gt; \%new_config ) ) {
        $log-&gt;reload( config =&gt; \%new_config );
    } else {
        warn &quot;unable to reload configuration&quot;;
        warn $log-&gt;errstr;
    }
</pre> <h3><b>set_pattern()</b></h3>
<p>With this option you can set your own placeholders. Example:</p>

<pre>    $log-&gt;set_pattern(&quot;%X&quot;, &quot;key_name&quot;, sub { &quot;value&quot; });
    # or
    $log-&gt;set_pattern(&quot;%X&quot;, &quot;key_name&quot;, &quot;value&quot;);
</pre>
<p>Then you can use this pattern in your message layout:</p>

<pre>    $log-&gt;add(file =&gt; {
        filename        =&gt; &quot;file.log&quot;,
        message_layout  =&gt; &quot;%X %m%N&quot;,
    });
</pre>
<p>Or use it with &quot;message_pattern&quot;:</p>

<pre>    sub func {
        my $m = shift;
        print &quot;$m-&gt;{key_name} $m-&gt;{message}\n&quot;;
    }
    $log-&gt;add(forward =&gt; {
        forward_to      =&gt; \&amp;func,
        message_pattern =&gt; &quot;%X %m&quot;,
    });
</pre>
<p>Note: valid character for the key name are: &quot;[%\w\-\.]+&quot;</p> <h3><b>set_level()</b></h3>
<p>With this method it's possible to change the log level at runtime.</p>
<p>To change the log level it's necessary to use a alias - see option &quot;alias&quot;.</p>

<pre>    $log-&gt;set_level(
        $alias =&gt; { # option alias
            minlevel =&gt; $new_minlevel,
            maxlevel =&gt; $new_maxlevel,
        }
    );
</pre> <h3><b>set_default_param()</b></h3>
<p>With this methods it's possible to overwrite the default settings for new outputs.</p>
<p>Normally you would do something like</p>

<pre>    $log-&gt;add(
        file =&gt; {
            filename =&gt; &quot;debug.log&quot;,
            maxlevel =&gt; &quot;info&quot;,
            timeformat =&gt; &quot;%b %d %Y %H:%M:%S&quot;,
            message_layout =&gt; &quot;[%T] %L %P %t %m (%C)&quot;
        }
    );
    $log-&gt;add(
        file =&gt; {
            filename =&gt; &quot;error.log&quot;,
            maxlevel =&gt; &quot;error&quot;,
            timeformat =&gt; &quot;%b %d %Y %H:%M:%S&quot;,
            message_layout =&gt; &quot;[%T] %L %P %t %m (%C)&quot;
        }
    );
</pre>
<p>Now you can simplify it with</p>

<pre>    $log-&gt;set_default_param(
        timeformat =&gt; &quot;%b %d %Y %H:%M:%S&quot;,
        message_layout =&gt; &quot;[%T] %L %P %t %m (%C)&quot;
    );
    $logg-&gt;add(
        file =&gt; {
            filename =&gt; &quot;debug.log&quot;,
            maxlevel =&gt; &quot;info&quot;
        }
    );
    $log-&gt;add(
        file =&gt; {
            filename =&gt; &quot;error.log&quot;,
            maxlevel =&gt; &quot;error&quot;
        }
    );
</pre> <h3><b>create_logger()</b></h3>
<p>&quot;create_logger()&quot; is the same like &quot;new()&quot; but it creates a global logger.</p>

<pre>    my $log = Log::Handler-&gt;create_logger(&quot;myapp&quot;);
</pre> <h3><b>get_logger()</b></h3>
<p>With &quot;get_logger()&quot; it's possible to get a logger that was created with &quot;create_logger()&quot; or with</p>

<pre>    use Log::Handler &quot;myapp&quot;;
</pre>
<p>Just call</p>

<pre>    my $log = Log::Handler-&gt;get_logger(&quot;myapp&quot;);
</pre>
<p>If the logger does not exists then a new logger will be created and returned.</p> <h3><b>exists_logger()</b></h3>
<p>With &quot;exists_logger()&quot; it's possible to check if a logger exists and it returns TRUE or FALSE.</p> <h2>EXAMPLES</h2>
<p>Log::Handler::Examples</p> <h2>BENCHMARK</h2>
<p>The benchmark (examples/benchmark/benchmark.pl) runs on a Intel Core i7-920 with the following result:</p>

<pre>    simple pattern output took     :  1 wallclock secs ( 1.26 usr +  0.01 sys =  1.27 CPU) @ 78740.16/s (n=100000)
    default pattern output took    :  2 wallclock secs ( 2.08 usr +  0.15 sys =  2.23 CPU) @ 44843.05/s (n=100000)
    complex pattern output took    :  4 wallclock secs ( 3.22 usr +  0.23 sys =  3.45 CPU) @ 28985.51/s (n=100000)
    message pattern output took    :  3 wallclock secs ( 2.72 usr +  0.16 sys =  2.88 CPU) @ 34722.22/s (n=100000)
    suppressed output took         :  0 wallclock secs ( 0.08 usr +  0.00 sys =  0.08 CPU) @ 1250000.00/s (n=100000)
    filtered caller output took    :  2 wallclock secs ( 2.10 usr +  0.68 sys =  2.78 CPU) @ 35971.22/s (n=100000)
    suppressed caller output took  :  1 wallclock secs ( 0.54 usr +  0.00 sys =  0.54 CPU) @ 185185.19/s (n=100000)
    filtered messages output took  :  3 wallclock secs ( 2.62 usr +  0.08 sys =  2.70 CPU) @ 37037.04/s (n=100000)
</pre> <h2>EXTENSIONS</h2>
<p>Send me a mail if you have questions.</p> <h2>PREREQUISITES</h2>
<p>Prerequisites for all modules:</p>

<pre>    Carp
    Data::Dumper
    Fcntl
    Params::Validate
    POSIX
    Time::HiRes
    Sys::Hostname
    UNIVERSAL
</pre>
<p>Recommended modules:</p>

<pre>    Config::General
    Config::Properties
    DBI
    IO::Socket
    Net::SMTP
    YAML
</pre>
<p>Just for the test suite:</p>

<pre>    File::Spec
    Test::More
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>QUESTIONS</h2>
<p>Do you have any questions or ideas?</p>
<p>MAIL: &lt;jschulz.cpan(at)bloonix.de&gt;</p>
<p>IRC: irc.perl.org#perl</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
