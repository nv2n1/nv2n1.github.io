---
title: "Plack::Middleware::LogErrors(3)"
name: "plack-middleware-logerrors"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-logerrors/"
description: "Plack::Middleware::LogErrors – Map psgi.errors to psgix.logger or other logger"
---

<p>Plack::Middleware::LogErrors – Map psgi.errors to psgix.logger or other logger</p> <h2>VERSION</h2>
<p>version 0.003</p> <h2>SYNOPSIS</h2>
<p>Using a logger you have already configured (using Log::Dispatch as an example):</p><pre><code>    use Log::Dispatch;
    my $logger = Log::Dispatch-&gt;new;
    $logger-&gt;add( Log::Dispatch::File-&gt;new(...) );
    builder {
        enable 'LogDispatch', logger =&gt; $logger;
        enable 'LogErrors';
        $app;
    }</code></pre><p>Using an explicitly defined logger:</p><pre><code>    builder {
        enable 'LogErrors', logger =&gt; sub {
            my $args = shift;
            $logger-&gt;log(%$args);
        };
        $app;
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;psgi.errors&quot; defaults to &quot;STDERR&quot; in most backends, which results in content going somewhere unhelpful like the server console.</p>
<p>This middleware simply remaps the &quot;psgi.errors&quot; stream to the &quot;psgix.logger&quot; stream, or an explicit logger that you provide.</p>
<p>This is especially handy when used in combination with other middlewares such as Plack::Middleware::LogWarn (which diverts Perl warnings to &quot;psgi.errors&quot;); Plack::Middleware::HTTPExceptions (which diverts uncaught exceptions to &quot;psgi.errors&quot;); and Plack::Middleware::AccessLog, which defaults to &quot;psgi.errors&quot; when not passed a logger -- which is also automatically applied via plackup (so if you provided no &quot;--access-log&quot; option indicating a filename, &quot;psgi.errors&quot; is used).</p> <h2>CONFIGURATION</h2> <h3>&quot;logger&quot;</h3>
<p>A code reference for logging messages, that conforms to the psgix.logger specification. If not provided, &quot;psgix.logger&quot; is used, or the application will generate an error at runtime if there is no such logger configured.</p> <h2>SEE ALSO</h2>
<ul> <li>PSGI::Extensions - the definition of &quot;psgix.logger&quot;</li> <li>&quot;The Error Stream&quot; in PSGI - the definition of &quot;psgi.errors&quot;</li> <li>Plack::Middleware::LogWarn - maps warnings to &quot;psgi.errors&quot;</li> <li>Plack::Middleware::HTTPExceptions - maps exceptions to &quot;psgi.errors&quot;</li> <li>Plack::Middleware::LogDispatch - use a Log::Dispatch logger for &quot;psgix.logger&quot;</li> <li>Plack::Middleware::Log4perl - use a Log::Log4perl logger for &quot;psgix.logger&quot;</li> <li>Plack::Middleware::SimpleLogger - essentially the opposite of this module!</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Plack-Middleware-LogErrors&gt; (or bug-Plack-Middleware-LogErrors@rt.cpan.org &lt;mailto:bug-Plack-Middleware-LogErrors@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;https://groups.google.com/forum/#!forum/psgi-plack&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#plack&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#plack&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot;.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
