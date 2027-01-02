---
title: "Log::Handler::Examples(3)"
name: "log-handler-examples"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-examples/"
description: "Log::Handler::Examples – Examples."
---

<p>Log::Handler::Examples – Examples.</p> <h2>CREATE LOGGER</h2>
<p>Quite simple</p>

<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add( screen =&gt; \%options );
</pre>
<p>Create a application wide logger</p>

<pre>    my $log = Log::Handler-&gt;create_logger(&quot;myapp&quot;);
    $log-&gt;add( screen =&gt; \%options );
</pre>
<p>Once created you can use the application logger in all modules of your project:</p>

<pre>    package MyApp;
    use Log::Handler;
    my $log = Log::Handler-&gt;create_logger(&quot;myapp&quot;);
    $log-&gt;add( screen =&gt; \%options );
    package MyApp::Admin;
    use Log::Handler;
    my $log = Log::Handler-&gt;get_logger(&quot;myapp&quot;);
    $log-&gt;info(&quot;message&quot;);
</pre> <h2>ADD OUTPUTS</h2>
<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add( dbi     =&gt; \%options );
    $log-&gt;add( email   =&gt; \%options );
    $log-&gt;add( file    =&gt; \%options );
    $log-&gt;add( forward =&gt; \%options );
    $log-&gt;add( screen  =&gt; \%options );
    $log-&gt;add( socket  =&gt; \%options );
</pre>
<p>This is the same like</p>

<pre>    $log-&gt;add( &quot;Log::Handler::Output::DBI&quot;     =&gt; \%options );
    $log-&gt;add( &quot;Log::Handler::Output::Email&quot;   =&gt; \%options );
    $log-&gt;add( &quot;Log::Handler::Output::File&quot;    =&gt; \%options );
    $log-&gt;add( &quot;Log::Handler::Output::Forward&quot; =&gt; \%options );
    $log-&gt;add( &quot;Log::Handler::Output::Screen&quot;  =&gt; \%options );
    $log-&gt;add( &quot;Log::Handler::Output::Socket&quot;  =&gt; \%options );
</pre> <h2>RELOAD THE LOGGER</h2> <h3>Quite simple</h3>
<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;config(config =&gt; &quot;logger.conf&quot;);
    $log-&gt;reload(config =&gt; &quot;logger.conf&quot;);
</pre> <h3>Reload on HUP</h3>
<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;config(config =&gt; &quot;logger.conf&quot;);
    $SIG{HUP} = sub {
        unless ($log-&gt;reload(config =&gt; &quot;logger.conf&quot;)) {
            warn &quot;unable to reload configuration&quot;;
            warn $log-&gt;errstr;
        }
    };
</pre> <h3>Validate first</h3>
<p>It's possible to make a configuration check before you reload:</p>

<pre>    $log-&gt;validate(config =&gt; &quot;logger.conf&quot;)
        or warn $log-&gt;errstr;
</pre> <h2>LOG VIA DBI</h2>
<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        dbi =&gt; {
            database   =&gt; &quot;database&quot;,
            driver     =&gt; &quot;mysql&quot;,
            host       =&gt; &quot;127.0.0.1&quot;,
            port       =&gt; 3306,
            user       =&gt; &quot;user&quot;,
            password   =&gt; &quot;password&quot;,
            table      =&gt; &quot;messages&quot;,
            columns    =&gt; [ qw/level ctime cdate pid hostname caller progname mtime message/ ],
            values     =&gt; [ qw/%level %time %date %pid %hostname %caller %progname %mtime %message/ ],
            maxlevel   =&gt; &quot;error&quot;,
            minlevel   =&gt; &quot;emergency&quot;
            newline    =&gt; 0,
            message_pattern =&gt; &quot;%L %T %D %P %H %C %S %t %m&quot;,
        }
    );
    $log-&gt;error(&quot;log an error&quot;);
</pre>
<p>Or with &quot;dbname&quot;</p>

<pre>    $log-&gt;add(
        dbi =&gt; {
            dbname     =&gt; &quot;database&quot;,
            driver     =&gt; &quot;Pg&quot;,
            host       =&gt; &quot;127.0.0.1&quot;,
            port       =&gt; 5432,
            user       =&gt; &quot;user&quot;,
            password   =&gt; &quot;password&quot;,
            table      =&gt; &quot;messages&quot;,
            columns    =&gt; [ qw/level ctime cdate pid hostname caller progname mtime message/ ],
            values     =&gt; [ qw/%level %time %date %pid %hostname %caller %progname %mtime %message/ ],
            maxlevel   =&gt; &quot;error&quot;,
            minlevel   =&gt; &quot;emergency&quot;
            newline    =&gt; 0,
            message_pattern =&gt; &quot;%L %T %D %P %H %C %S %t %m&quot;,
        }
    );
</pre>
<p>Or with &quot;data_source&quot;</p>

<pre>    $log-&gt;add(
        dbi =&gt; {
            data_source =&gt; &quot;dbi:SQLite:dbname=database.sqlite&quot;,
            table       =&gt; &quot;messages&quot;,
            columns     =&gt; [ qw/level ctime cdate pid hostname caller progname mtime message/ ],
            values      =&gt; [ qw/%level %time %date %pid %hostname %caller %progname %mtime %message/ ],
            maxlevel    =&gt; &quot;error&quot;,
            minlevel    =&gt; &quot;emergency&quot;
            newline     =&gt; 0,
            message_pattern =&gt; &quot;%L %T %D %P %H %C %S %t %m&quot;,
        }
    );
</pre> <h2>LOG VIA EMAIL</h2>
<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        email =&gt; {
            host     =&gt; &quot;mx.bar.example&quot;,
            hello    =&gt; &quot;EHLO my.domain.example&quot;,
            timeout  =&gt; 30,
            from     =&gt; &quot;bar@foo.example&quot;,
            to       =&gt; &quot;foo@bar.example&quot;,
            subject  =&gt; &quot;your subject&quot;,
            buffer   =&gt; 0,
            maxlevel =&gt; &quot;emergency&quot;,
            minlevel =&gt; &quot;emergency&quot;,
            message_pattern =&gt; '%L',
        }
    );
    $log-&gt;emergency(&quot;log an emergency issue&quot;);
</pre> <h2>LOG VIA SENDMAIL</h2>
<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        sendmail =&gt; {
            from     =&gt; &quot;bar@foo.example&quot;,
            to       =&gt; &quot;foo@bar.example&quot;,
            subject  =&gt; &quot;your subject&quot;,
            maxlevel =&gt; &quot;error&quot;,
            minlevel =&gt; &quot;error&quot;,
            message_pattern =&gt; '%L',
        }
    );
    $log-&gt;emergency(&quot;message&quot;);
</pre> <h2>LOG VIA FILE</h2>
<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        file =&gt; {
            filename =&gt; &quot;file1.log&quot;,
            maxlevel =&gt; 7,
            minlevel =&gt; 0
        }
    );
    $log-&gt;error(&quot;log an error&quot;);
</pre> <h2>LOG VIA FORWARD</h2>
<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        forward =&gt; {
            forward_to      =&gt; \&amp;my_func,
            message_pattern =&gt; [ qw/%L %T %P %H %C %S %t/ ],
            message_layout  =&gt; &quot;%m&quot;,
            maxlevel        =&gt; &quot;info&quot;,
        }
    );
    $log-&gt;info(&quot;log a information&quot;);
    sub my_func {
        my $params = shift;
        print Dumper($params);
    }
</pre> <h2>LOG VIA SCREEN</h2>
<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        screen =&gt; {
            log_to   =&gt; &quot;STDERR&quot;,
            maxlevel =&gt; &quot;info&quot;,
        }
    );
    $log-&gt;info(&quot;log to the screen&quot;);
</pre> <h2>LOG VIA SOCKET</h2>
<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        socket =&gt; {
            peeraddr =&gt; &quot;127.0.0.1&quot;,
            peerport =&gt; 44444,
            maxlevel =&gt; &quot;info&quot;,
            die_on_errors =&gt; 0,
        }
    );
    while ( 1 ) {
        $log-&gt;info(&quot;test&quot;)
            or warn &quot;unable to send message: &quot;, $log-&gt;errstr;
        sleep 1;
    }
</pre> <h3>SIMPLE SOCKET SERVER (TCP)</h3>
<pre>    use strict;
    use warnings;
    use IO::Socket::INET;
    use Log::Handler::Output::File;
    my $sock = IO::Socket::INET-&gt;new(
        LocalAddr =&gt; &quot;127.0.0.1&quot;,
        LocalPort =&gt; 44444,
        Listen    =&gt; 2,
    ) or die $!;
    my $file = Log::Handler::Output::File-&gt;new(
        filename =&gt; &quot;file.log&quot;,
        fileopen =&gt; 1,
        reopen   =&gt; 1,
    );
    while ( 1 ) {
        $file-&gt;log(message =&gt; &quot;waiting for next connection\n&quot;);
        while (my $request = $sock-&gt;accept) {
            my $ipaddr = sprintf(&quot;%-15s&quot;, $request-&gt;peerhost);
            while (my $message = &lt;$request&gt;) {
                $file-&gt;log(message =&gt; &quot;$ipaddr - $message&quot;);
            }
        }
    }
</pre> <h2>DIFFERENT OUTPUTS</h2>
<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        file =&gt; {
            filename =&gt; &quot;common.log&quot;,
            maxlevel =&gt; 6,
            minlevel =&gt; 5,
        }
    );
    $log-&gt;add(
        file =&gt; {
            filename =&gt; &quot;error.log&quot;,
            maxlevel =&gt; 4,
            minlevel =&gt; 0,
        }
    );
    $log-&gt;add(
        email =&gt; {
            host     =&gt; &quot;mx.bar.example&quot;,
            hello    =&gt; &quot;EHLO my.domain.example&quot;,
            timeout  =&gt; 120,
            from     =&gt; &quot;bar@foo.example&quot;,
            to       =&gt; &quot;foo@bar.example&quot;,
            subject  =&gt; &quot;your subject&quot;,
            buffer   =&gt; 0,
            maxlevel =&gt; 0,
        }
    );
    # log to common.log
    $log-&gt;info(&quot;this is a info message&quot;);
    # log to error.log
    $log-&gt;warning(&quot;this is a warning&quot;);
    # log to error.log and to foo@bar.example
    $log-&gt;emergency(&quot;this is a emergency message&quot;);
</pre> <h2>FILTER MESSAGES</h2>
<pre>    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        screen =&gt; {
            maxlevel =&gt; 6,
            filter_message =&gt; {
                match1    =&gt; &quot;foo&quot;,
                match2    =&gt; &quot;bar&quot;,
                match3    =&gt; &quot;baz&quot;,
                condition =&gt; &quot;(match1 &amp;&amp; match2) &amp;&amp; !match3&quot;
            }
        }
    );
    $log-&gt;info(&quot;foo&quot;);
    $log-&gt;info(&quot;foo bar&quot;);
    $log-&gt;info(&quot;foo baz&quot;);
</pre> <h3>FILTER CALLER</h3>
<p>This example shows you how it's possible to debug messages only from a special namespace.</p>

<pre>    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        file =&gt; {
            filename =&gt; &quot;file1.log&quot;,
            maxlevel =&gt; &quot;warning&quot;,
        }
    );
    $log-&gt;add(
        screen =&gt; {
            maxlevel =&gt; &quot;debug&quot;,
            message_layout =&gt; &quot;message from %p - %m&quot;,
            filter_caller  =&gt; qr/^Foo::Bar\z/,
        }
    );
    $log-&gt;warning(&quot;a warning here&quot;);
    package Foo::Bar;
    $log-&gt;info(&quot;an info here&quot;);
    1;
</pre> <h3>ANOTHER FILTER</h3>
<pre>    filter_message =&gt; &quot;as string&quot;
    filter_message =&gt; qr/as regexp/
    filter_message =&gt; sub { shift-&gt;{message} =~ /as code ref/ }
    # or with conditions
    filter_message =&gt; {
        match1    =&gt; &quot;as string&quot;,
        match2    =&gt; qr/as regexp/,
        condition =&gt; &quot;match1 || match2&quot;,
    }
    filter_caller =&gt; &quot;as string&quot;
    filter_caller =&gt; qr/as regexp/
</pre> <h2>CONFIG</h2>
<p>Examples:</p>

<pre>    my $log = Log::Handler-&gt;new( config =&gt; &quot;logger.conf&quot; );
    # or
    $log-&gt;add( config =&gt; &quot;logger.conf&quot; );
    # or
    $log-&gt;config( config =&gt; &quot;logger.conf&quot; );
</pre>
<p>Example with Config::General.</p>
<p>Script:</p>

<pre>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;config( config =&gt; &quot;logger.conf&quot; );
</pre>
<p>Config (logger.conf):</p>

<pre>    &lt;file&gt;
        alias    = common
        filename = example.log
        maxlevel = info
        minlevel = warn
    &lt;/file&gt;
    &lt;file&gt;
        alias    = error
        filename = example-error.log
        maxlevel = warn
        minlevel = emergency
    &lt;/file&gt;
    &lt;file&gt;
        alias    = debug
        filename = example-debug.log
        maxlevel = debug
        minlevel = debug
    &lt;/file&gt;
    &lt;screen&gt;
        log_to   = STDERR
        dump     = 1
        maxlevel = debug
        minlevel = debug
    &lt;/screen&gt;
</pre> <h2>CHECK FOR ACTIVE LEVELS</h2>
<p>It can be very useful if you want to check if a level is active.</p>

<pre>    use Log::Handler;
    use Data::Dumper;
    my $log = Log::Handler-&gt;new();
    $log-&gt;add(
        file =&gt; {
            filename   =&gt; &quot;file1.log&quot;,
            maxlevel   =&gt; 4,
        }
    );
    my %hash = (foo =&gt; 1, bar =&gt; 2);
</pre>
<p>Now you want to dump the hash, but not in any case.</p>

<pre>    if ( $log-&gt;is_debug ) {
        my $dump = Dumper(\%hash);
        $log-&gt;debug($dump);
    }
</pre>
<p>This would dump the hash only if the level debug is active.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
