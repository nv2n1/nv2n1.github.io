---
title: "MooX::Role::Logger(3)"
name: "moox-role-logger"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-role-logger/"
description: "MooX::Role::Logger – Provide logging via Log::Any"
---

<p>MooX::Role::Logger – Provide logging via Log::Any</p> <h2>VERSION</h2>
<p>version 0.005</p> <h2>SYNOPSIS</h2>
<p>In your modules:</p><pre><code>    package MyModule;
    use Moose;
    with 'MooX::Role::Logger';
    sub run {
        my ($self) = @_;
        $self-&gt;cry;
    }
    sub cry {
        my ($self) = @_;
        $self-&gt;_logger-&gt;info("I'm sad");
    }</code></pre><p>In your application:</p><pre><code>    use MyModule;
    use Log::Any::Adapter ('File', '/path/to/file.log');
    MyModule-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This role provides universal logging via Log::Any. The class using this role doesn't need to know or care about the details of log configuration, implementation or destination.</p>
<p>Use it when you want your module to offer logging capabilities, but don't know who is going to use your module or what kind of logging they will implement. This role lets you do your part and leaves actual log setup and routing to someone else.</p>
<p>The application that ultimately uses your module can then choose to direct log messages somewhere based on its own needs and configuration with Log::Any::Adapter.</p>
<p>This role is based on Moo so it should work with either Moo or Moose based classes.</p> <h2>USAGE</h2> <h3>Testing</h3>
<p>Testing with Log::Any is pretty easy, thanks to Log::Any::Test. Just load that before Log::Any loads and your log messages get sent to a test adapter that includes testing methods:</p>

<pre>    use Test::More 0.96;
    use Log::Any::Test;
    use Log::Any qw/$log/;
    use lib 't/lib';
    use MyModule;
    MyModule-&gt;new-&gt;cry;
    $log-&gt;contains_ok( qr/I'm sad/, &quot;got log message&quot; );
    done_testing;
</pre> <h3>Customizing</h3>
<p>If you have a whole set of classes that should log with a single category, create your own role and set the &quot;_build__logger_category&quot; there:</p>

<pre>    package MyLibrary::Role::Logger;
    use Moo::Role;
    with 'MooX::Role::Logger';
    sub _build__logger_category { &quot;MyLibrary&quot; }
</pre>
<p>Then in your other classes, use your custom role:</p>

<pre>    package MyLibrary::Foo;
    use Moo;
    with 'MyLibrary::Role::Logger'
</pre> <h2>METHODS</h2> <h3>_logger</h3>
<p>Returns a logging object. See Log::Any for a list of logging methods it accepts.</p> <h3>_build__logger_category</h3>
<p>Override to set the category used for logging. Defaults to the class name of the object (which could be a subclass). You can override to lock it to a particular name:</p>

<pre>    sub _build__logger_category { __PACKAGE__ }
</pre> <h2>SEE ALSO</h2>
<p>Since MooX::Role::Logger is universal, you have to use it with one of several Log::Any::Adapter classes:</p>
<ul> <li>Log::Any::Adapter::File</li> <li>Log::Any::Adapter::Stderr</li> <li>Log::Any::Adapter::Stdout</li> <li>Log::Any::Adapter::ScreenColoredLevel</li> <li>Log::Any::Adapter::Dispatch</li> <li>Log::Any::Adapter::Syslog</li> <li>Log::Any::Adapter::Log4perl</li>
</ul>
<p>These other logging roles are specific to particular logging packages, rather than being universal:</p>
<ul> <li>MooseX::LazyLogDispatch</li> <li>MooseX::Log::Log4perl</li> <li>MooseX::LogDispatch</li> <li>MooseX::Role::LogHandler</li> <li>MooseX::Role::Loggable (uses Log::Dispatchouli)</li> <li>Role::Log::Syslog::Fast</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/MooX-Role-Logger/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/MooX-Role-Logger&gt;</p>

<pre>  git clone https://github.com/dagolden/MooX-Role-Logger.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
