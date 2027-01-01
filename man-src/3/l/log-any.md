---
title: "Log::Any(3)"
name: "log-any"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any/"
description: "Log::Any – Bringing loggers and listeners together"
---

<p>Log::Any – Bringing loggers and listeners together</p> <h2>VERSION</h2>
<p>version 1.720</p> <h2>SYNOPSIS</h2>
<p>In a CPAN or other module:</p><pre><code>    package Foo;
    use Log::Any qw($log);
    # log a string
    $log-&gt;error("an error occurred");
    # log a string and some data
    $log-&gt;info("program started",
        {progname =&gt; $0, pid =&gt; $$, perl_version =&gt; $]});
    # log a string and data using a format string
    $log-&gt;debugf("arguments are: %s", \@_);
    # log an error and throw an exception
    die $log-&gt;fatal("a fatal error occurred");</code></pre><p>In a Moo/Moose-based module:</p><pre><code>    package Foo;
    use Log::Any ();
    use Moo;
    has log =&gt; (
        is =&gt; 'ro',
        default =&gt; sub { Log::Any-&gt;get_logger },
    );</code></pre><p>In your application:</p><pre><code>    use Foo;
    use Log::Any::Adapter;
    # Send all logs to Log::Log4perl
    Log::Any::Adapter-&gt;set('Log4perl');
    # Send all logs to Log::Dispatch
    my $log = Log::Dispatch-&gt;new(outputs =&gt; [[ ... ]]);
    Log::Any::Adapter-&gt;set( 'Dispatch', dispatcher =&gt; $log );
    # See Log::Any::Adapter documentation for more options</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Log::Any&quot; provides a standard log production API for modules. Log::Any::Adapter allows applications to choose the mechanism for log consumption, whether screen, file or another logging mechanism like Log::Dispatch or Log::Log4perl.</p>
<p>Many modules have something interesting to say. Unfortunately there is no standard way for them to say it - some output to STDERR, others to &quot;warn&quot;, others to custom file logs. And there is no standard way to get a module to start talking - sometimes you must call a uniquely named method, other times set a package variable.</p>
<p>This being Perl, there are many logging mechanisms available on CPAN. Each has their pros and cons. Unfortunately, the existence of so many mechanisms makes it difficult for a CPAN author to commit his/her users to one of them. This may be why many CPAN modules invent their own logging or choose not to log at all.</p>
<p>To untangle this situation, we must separate the two parts of a logging API. The first, <i>log production</i>, includes methods to output logs (like &quot;$log-&gt;debug&quot;) and methods to inspect whether a log level is activated (like &quot;$log-&gt;is_debug&quot;). This is generally all that CPAN modules care about. The second, <i>log consumption</i>, includes a way to configure where logging goes (a file, the screen, etc.) and the code to send it there. This choice generally belongs to the application.</p>
<p>A CPAN module uses &quot;Log::Any&quot; to get a log producer object. An application, in turn, may choose one or more logging mechanisms via Log::Any::Adapter, or none at all.</p>
<p>&quot;Log::Any&quot; has a very tiny footprint and no dependencies beyond Perl 5.8.1, which makes it appropriate for even small CPAN modules to use. It defaults to 'null' logging activity, so a module can safely log without worrying about whether the application has chosen (or will ever choose) a logging mechanism.</p>
<p>See &lt;http://www.openswartz.com/2007/09/06/standard-logging-api/&gt; for the original post proposing this module.</p> <h2>LOG LEVELS</h2>
<p>&quot;Log::Any&quot; supports the following log levels and aliases, which is meant to be inclusive of the major logging packages:</p>

<pre>     trace
     debug
     info (inform)
     notice
     warning (warn)
     error (err)
     critical (crit, fatal)
     alert
     emergency
</pre>
<p>Levels are translated as appropriate to the underlying logging mechanism. For example, log4perl only has six levels, so we translate 'notice' to 'info' and the top three levels to 'fatal'. See the documentation of an adapter class for specifics.</p> <h2>CATEGORIES</h2>
<p>Every logger has a category, generally the name of the class that asked for the logger. Some logging mechanisms, like log4perl, can direct logs to different places depending on category.</p> <h2>PRODUCING LOGS (FOR MODULES)</h2> <h3>Getting a logger</h3>
<p>The most convenient way to get a logger in your module is:</p>

<pre>    use Log::Any qw($log);
</pre>
<p>This creates a package variable <i>$log</i><i></i> and assigns it to the logger for the current package. It is equivalent to</p>

<pre>    our $log = Log::Any-&gt;get_logger;
</pre>
<p>In general, to get a logger for a specified category:</p>

<pre>    my $log = Log::Any-&gt;get_logger(category =&gt; $category)
</pre>
<p>If no category is specified, the calling package is used.</p>
<p>A logger object is an instance of Log::Any::Proxy, which passes on messages to the Log::Any::Adapter handling its category.</p>
<p>If the &quot;proxy_class&quot; argument is passed, an alternative to Log::Any::Proxy (such as a subclass) will be instantiated and returned instead. The argument is automatically prepended with &quot;Log::Any::Proxy::&quot;. If instead you want to pass the full name of a proxy class, prefix it with a &quot;+&quot;. E.g.</p>

<pre>    # Log::Any::Proxy::Foo
    my $log = Log::Any-&gt;get_logger(proxy_class =&gt; 'Foo');
    # MyLog::Proxy
    my $log = Log::Any-&gt;get_logger(proxy_class =&gt; '+MyLog::Proxy');
</pre> <h3>Logging</h3>
<p>To log a message, pass a single string to any of the log levels or aliases. e.g.</p>

<pre>    $log-&gt;error(&quot;this is an error&quot;);
    $log-&gt;warn(&quot;this is a warning&quot;);
    $log-&gt;warning(&quot;this is also a warning&quot;);
</pre>
<p>The log string will be returned so that it can be used further (e.g. for a &quot;die&quot; or &quot;warn&quot; call).</p>
<p>You should <b>not</b> include a newline in your message; that is the responsibility of the logging mechanism, which may or may not want the newline.</p>
<p>If you want to log additional structured data alongside with your string, you can add a single hashref after your log string. e.g.</p>

<pre>    $log-&gt;info(&quot;program started&quot;,
        {progname =&gt; $0, pid =&gt; $$, perl_version =&gt; $]});
</pre>
<p>If the configured Log::Any::Adapter does not support logging structured data, the hash will be converted to a string using Data::Dumper.</p>
<p>There are also versions of each of the logging methods with an additional &quot;f&quot; suffix (&quot;infof&quot;, &quot;errorf&quot;, &quot;debugf&quot;, etc.) that format a list of arguments. The specific formatting mechanism and meaning of the arguments is controlled by the Log::Any::Proxy object.</p>

<pre>    $log-&gt;errorf(&quot;an error occurred: %s&quot;, $@);
    $log-&gt;debugf(&quot;called with %d params: %s&quot;, $param_count, \@params);
</pre>
<p>By default it renders like &quot;sprintf&quot;, with the following additional features:</p>
<ul> <li>Any complex references (like &quot;\@params&quot; above) are automatically converted to single-line strings with Data::Dumper.</li> <li>Any undefined values are automatically converted to the string &quot;&lt;undef&gt;&quot;.</li>
</ul> <h3>Log level detection</h3>
<p>To detect whether a log level is on, use &quot;is_&quot; followed by any of the log levels or aliases. e.g.</p>

<pre>    if ($log-&gt;is_info()) { ... }
    $log-&gt;debug(&quot;arguments are: &quot; . Dumper(\@_))
        if $log-&gt;is_debug();
</pre>
<p>This is important for efficiency, as you can avoid the work of putting together the logging message (in the above case, stringifying @_) if the log level is not active.</p>
<p>The formatting methods (&quot;infof&quot;, &quot;errorf&quot;, etc.) check the log level for you.</p>
<p>Some logging mechanisms don't support detection of log levels. In these cases the detection methods will always return 1.</p>
<p>In contrast, the default logging mechanism - Null - will return 0 for all detection methods.</p> <h3>Log context data</h3>
<p>&quot;Log::Any&quot; supports logging context data by exposing the &quot;context&quot; hashref. All the key/value pairs added to this hash will be printed with every log message. You can localize the data so that it will be removed again automatically at the end of the block:</p>

<pre>    $log-&gt;context-&gt;{directory} = $dir;
    for my $file (glob &quot;$dir/*&quot;) {
        local $log-&gt;context-&gt;{file} = basename($file);
        $log-&gt;warn(&quot;Can't read file!&quot;) unless -r $file;
    }
</pre>
<p>This will produce the following line:</p>

<pre>    Can't read file! {directory =&gt; '/foo',file =&gt; 'bar'}
</pre>
<p>If the configured Log::Any::Adapter does not support structured data, the context hash will be converted to a string using Data::Dumper, and will be appended to the log message.</p> <h3>Setting an alternate default logger</h3>
<p>When no other adapters are configured for your logger, &quot;Log::Any&quot; uses the &quot;default_adapter&quot;. To choose something other than Null as the default, either set the &quot;LOG_ANY_DEFAULT_ADAPTER&quot; environment variable, or pass it as a parameter when loading &quot;Log::Any&quot;</p>

<pre>    use Log::Any '$log', default_adapter =&gt; 'Stderr';
</pre>
<p>The name of the default class follows the same rules as used by Log::Any::Adapter.</p>
<p>To pass arguments to the default adapter's constructor, use an arrayref:</p>

<pre>    use Log::Any '$log', default_adapter =&gt; [ 'File' =&gt; '/var/log/mylog.log' ];
</pre>
<p>When a consumer configures their own adapter, the default adapter will be overridden. If they later remove their adapter, the default adapter will be used again.</p> <h3>Configuring the proxy</h3>
<p>Any parameters passed on the import line or via the &quot;get_logger&quot; method are passed on to the Log::Any::Proxy constructor.</p>

<pre>    use Log::Any '$log', filter =&gt; \&amp;myfilter;
</pre> <h3>Testing</h3>
<p>Log::Any::Test provides a mechanism to test code that uses &quot;Log::Any&quot;.</p> <h2>CONSUMING LOGS (FOR APPLICATIONS)</h2>
<p>Log::Any provides modules with a Log::Any::Proxy object, which is the log producer. To consume its output and direct it where you want (a file, the screen, syslog, etc.), you use Log::Any::Adapter along with a destination-specific subclass.</p>
<p>For example, to send output to a file via Log::Any::Adapter::File, your application could do this:</p>

<pre>    use Log::Any::Adapter ('File', '/path/to/file.log');
</pre>
<p>See the Log::Any::Adapter documentation for more details.</p>
<p>To detect if a consumer exists, use &quot;Log::Any-&gt;has_consumer&quot;.</p> <h2>Q &amp; A</h2>
<dl> 
<dt>Isn't Log::Any just yet another logging mechanism?</dt> 
<dd>No. &quot;Log::Any&quot; does not include code that knows how to log to a particular place (file, screen, etc.) It can only forward logging requests to another logging mechanism.</dd> 
<dt>Why don't you just pick the best logging mechanism, and use and promote it?</dt> 
<dd>Each of the logging mechanisms have their pros and cons, particularly in terms of how they are configured. For example, log4perl offers a great deal of power and flexibility but uses a global and potentially heavy configuration, whereas Log::Dispatch is extremely configuration-light but doesn't handle categories. There is also the unnamed future logger that may have advantages over either of these two, and all the custom in-house loggers people have created and cannot (for whatever reason) stop using.</dd> 
<dt>Is it safe for my critical module to depend on Log::Any?</dt> 
<dd>Our intent is to keep &quot;Log::Any&quot; minimal, and change it only when absolutely necessary. Most of the &quot;innovation&quot;, if any, is expected to occur in &quot;Log::Any::Adapter&quot;, which your module should not have to depend on (unless it wants to direct logs somewhere specific). &quot;Log::Any&quot; has no non-core dependencies.</dd> 
<dt>Why doesn't Log::Any use <i>insert modern Perl technique</i>?</dt> 
<dd>To encourage CPAN module authors to adopt and use &quot;Log::Any&quot;, we aim to have as few dependencies and chances of breakage as possible. Thus, no &quot;Moose&quot; or other niceties.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Doug Bell &lt;preaction@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>Stephen Thirlwall &lt;sdt@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Akron &lt;nils@diewald-online.de&gt;</li> <li>Andrew Grechkin &lt;andrew.grechkin@gmail.com&gt;</li> <li>Andrew Hewus Fresh &lt;andrew+github@afresh1.com&gt;</li> <li>bj5004 &lt;bartosz.jakubski@hurra.com&gt;</li> <li>cm-perl &lt;cm-perl@users.noreply.github.com&gt;</li> <li>Jonathan &lt;jjrs.pam+github@gmail.com&gt;</li> <li>Jonathan Rubin &lt;jon.rubin@grantstreet.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Konstantin S. Uvarin &lt;khedin@gmail.com&gt;</li> <li>Larry Leszczynski &lt;larryl@cpan.org&gt;</li> <li>Lucas Kanashiro &lt;kanashiro.duarte@gmail.com&gt;</li> <li>Maros Kollar &lt;maros.kollar@geizhals.at&gt;</li> <li>Maxim Vuets &lt;maxim.vuets@booking.com&gt;</li> <li>mephinet &lt;mephinet@gmx.net&gt;</li> <li>Michael Conrad &lt;mconrad@intellitree.com&gt;</li> <li>Mikko Koivunalho &lt;mikkoi@cpan.org&gt;</li> <li>Nick Tonkin &lt;1nickt@users.noreply.github.com&gt;</li> <li>Paul Durden &lt;alabamapaul@gmail.com&gt;</li> <li>Philipp Gortan &lt;philipp.gortan@apa.at&gt;</li> <li>Phill Legault &lt;saladdayllc@gmail.com&gt;</li> <li>Samuel Ng &lt;samuel.ng@grantstreet.com&gt;</li> <li>Shlomi Fish &lt;shlomif@shlomifish.org&gt;</li> <li>Sven Willenbuecher &lt;sven.willenbuecher@kuehne-nagel.com&gt;</li> <li>Tim Landscheidt &lt;tim@tim-landscheidt.de&gt;</li> <li>Tina Müller &lt;cpan2@tinita.de&gt;</li> <li>XSven &lt;XSven@users.noreply.github.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Jonathan Swartz, David Golden, and Doug Bell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
