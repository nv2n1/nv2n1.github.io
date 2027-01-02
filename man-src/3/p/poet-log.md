---
title: "Poet::Log(3)"
name: "poet-log"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-log/"
description: "Poet::Log – Poet logging"
---

<p>Poet::Log -- Poet logging</p> <h2>SYNOPSIS</h2>
<pre><code>    # In a conf file...
    log:
      defaults:
        level: info
        output: poet.log
        layout: "%d{dd/MMM/yyyy:HH:mm:ss.SS} [%p] %c - %m - %F:%L - %P%n"
      class:
        CHI:
          level: debug
          output: chi.log
          layout: "%d{dd/MMM/yyyy:HH:mm:ss.SS} %m - %P%n"
        MyApp::Foo:
          output: stdout
    # In a script...
    use Poet::Script qw($log);
    # In a module...
    use Poet qw($log);
    # In a component...
    my $log = $m-&gt;log;
    # For an arbitrary category...
    my $log = Poet::Log-&gt;get_logger(category =&gt; 'MyApp::Bar');
    # then...
    $log-&gt;error("an error occurred");
    $log-&gt;debugf("arguments are: %s", \@_)
        if $log-&gt;is_debug();</code></pre><h2>DESCRIPTION</h2>
<p>Poet uses Log::Any and Log::Log4perl for logging, with simplified configuration for the common case.</p>
<p>Log::Any is a logging abstraction that allows CPAN modules to log without knowing about which logging framework is in use. It supports standard logging methods (&quot;$log-&gt;debug&quot;, &quot;$log-&gt;is_debug&quot;) along with sprintf variants (&quot;$log-&gt;debugf&quot;).</p>
<p>Log4perl is a powerful logging package that provides just about any logging-related feature you'd want. One of its only drawbacks is its somewhat cumbersome configuration. So, we provide a way to configure Log4perl simply through Poet configuration if you just want common features.</p>
<p>Note: Log4perl is not a strict dependency for Poet. Log messages will simply not get logged until you install it or until you modify logging for your app.</p> <h2>CONFIGURATION</h2>
<p>The configurations below can go in any Poet conf file, e.g. &quot;local.cfg&quot; or &quot;global/log.cfg&quot;.</p>
<p>Here's a simple configuration that caches everything to &quot;logs/poet.log&quot; at &quot;info&quot; level. This is also the default if no configuration is present.</p>

<pre>    log:
      defaults:
        level: info
        output: poet.log
        layout: %d{dd/MMM/yyyy:HH:mm:ss.SS} [%p] %c - %m - %F:%L - %P%n
</pre>
<p>Here's a more involved configuration that maintains the same default, but adds several <i>categories</i> that are logged differently:</p>

<pre>    log:
      defaults:
        level: info
        output: poet.log
        layout: &quot;%d{dd/MMM/yyyy:HH:mm:ss.SS} [%p] %c - %m - %F:%L - %P%n&quot;
      category:
        CHI:
          level: debug
          output: chi.log
          layout: &quot;%d{dd/MMM/yyyy:HH:mm:ss.SS} %m - %P%n&quot;
        MyApp::Foo:
          output: stdout
</pre>
<p>For the default and for each category, you can specify three different settings:</p>
<ul> <li>level - one of the valid log4perl levels (fatal, error, warn, info, debug, trace)</li> <li>output - can be a relative filename (which will be placed in the Poet log directory), an absolute filename, or the special names &quot;stdout&quot; or &quot;stderr&quot;</li> <li>layout - a valid log4perl PatternLayout string.</li>
</ul>
<p>If a setting isn't defined for a specific category then it falls back to the default. In this example, &quot;MyApp::Foo&quot; will inherit the default level and layout.</p>
<p>Notice that we use '::' instead of '.' to specify hierarchical category names, because '.' would interfere with Poet::Conf dot notation.</p>
<p>Finally, if you must use a full Log4perl configuration file, you can specify it this way:</p>

<pre>    log:
      log4perl_conf: /path/to/log4perl.conf
</pre> <h2>USAGE</h2> <h3>Obtaining log handle</h3>
<ul> <li>In a script (log category will be 'main'):  <pre>    use Poet::Script qw($log);
    </pre> </li> <li>In a module &quot;MyApp::Foo&quot; (log category will be 'MyApp::Foo'):  <pre>    use Poet qw($log);
    </pre> </li> <li>In a component &quot;/foo/bar&quot; (log category will be 'Mason::Component::foo::bar'):  <pre>    my $log = $m-&gt;log;
    </pre> </li> <li>Manually for an arbitrary log category:  <pre>    my $log = Poet::Log-&gt;get_logger(category =&gt; 'Some::Category');
        
    # or
    
    my $log = MyApp::Log-&gt;get_logger(category =&gt; 'Some::Category');
    </pre> </li>
</ul> <h3>Using log handle</h3>
<pre>    $log-&gt;error(&quot;an error occurred&quot;);
    $log-&gt;debugf(&quot;arguments are: %s&quot;, \@_)
        if $log-&gt;is_debug();
</pre>
<p>See &quot;Log::Any|Log::Any&quot; for more details.</p> <h2>MODIFIABLE METHODS</h2>
<p>These methods are not intended to be called externally, but may be useful to override or modify with method modifiers in subclasses. Their APIs will be kept as stable as possible.</p>
<dl> 
<dt>initialize_logging</dt> 
<dd>Called once when the Poet environment is initialized. By default, initializes log4perl with the results of &quot;generate_log4perl_config&quot; and then calls &quot;Log::Any::Adapter-&gt;set('Log4perl')&quot;. You can modify this to initialize log4perl in your own way, or use a different Log::Any adapter, or use a completely different logging system.</dd> 
<dt>generate_log4perl_config</dt> 
<dd>Returns a log4perl config string based on Poet configuration. You can modify this to construct and return your own config.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
