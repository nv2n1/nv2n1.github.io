---
title: "Dancer2::Logger::Capture(3)"
name: "dancer2-logger-capture"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-logger-capture/"
description: "Dancer2::Logger::Capture – Capture dancer logs"
---

<p>Dancer2::Logger::Capture – Capture dancer logs</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<p>The basics:</p><pre><code>    set logger =&gt; "capture";
    my $trap = dancer_app-&gt;logger_engine-&gt;trapper;
    my $logs = $trap-&gt;read;</code></pre><p>A worked-out real-world example:</p><pre><code>    use Test::More tests =&gt; 2;
    use Dancer2;
    set logger =&gt; 'capture';
    warning "Danger!  Warning!";
    debug   "I like pie.";
    my $trap = dancer_app-&gt;logger_engine-&gt;trapper;
    is_deeply $trap-&gt;read, [
        { level =&gt; "warning", message =&gt; "Danger!  Warning!" },
        { level =&gt; "debug",   message =&gt; "I like pie.", }
    ];
    # each call to read cleans the trap
    is_deeply $trap-&gt;read, [];</code></pre><h2>DESCRIPTION</h2>
<p>This is a logger class for Dancer2 which captures all logs to an object.</p>
<p>Its primary purpose is for testing. Here is an example of a test:</p>

<pre>    use strict;
    use warnings;
    use Test::More;
    use Plack::Test;
    use HTTP::Request::Common;
    use Ref::Util qw&lt;is_coderef&gt;;
    {
        package App;
        use Dancer2;
        set log       =&gt; 'debug';
        set logger    =&gt; 'capture';
        get '/' =&gt; sub {
            log(debug =&gt; 'this is my debug message');
            log(core  =&gt; 'this should not be logged');
            log(info  =&gt; 'this is my info message');
        };
    }
    my $app = Dancer2-&gt;psgi_app;
    ok( is_coderef($app), 'Got app' );
    test_psgi $app, sub {
        my $cb = shift;
        my $res = $cb-&gt;( GET '/' );
        my $trap = App-&gt;dancer_app-&gt;logger_engine-&gt;trapper;
        is_deeply $trap-&gt;read, [
            { level =&gt; 'debug', message =&gt; 'this is my debug message' },
            { level =&gt; 'info',  message =&gt; 'this is my info message' },
        ];
        is_deeply $trap-&gt;read, [];
    };
    done_testing;
</pre> <h2>METHODS</h2> <h3>trapper</h3>
<p>Returns the Dancer2::Logger::Capture::Trap object used to capture and read logs.</p> <h2>SEE ALSO</h2>
<p>Dancer2::Core::Role::Logger, Dancer2::Logger::Capture::Trap</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
