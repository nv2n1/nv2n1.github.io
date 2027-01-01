---
title: "Catmandu::Logger(3)"
name: "catmandu-logger"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-logger/"
description: "Catmandu::Logger – A role for classes that need logging capabilities"
---

<p>Catmandu::Logger – A role for classes that need logging capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::View;
    use Moo;
    with 'Catmandu::Logger';
    sub something {
        my ($self) = @_;
        $self-&gt;log-&gt;debug("started bar"); # logs with default class catergory "MyApp::View"
        $self-&gt;log-&gt;error("started bar");
    }</code></pre><h2>DESCRIPTION</h2>
<p>A logging role building a very lightweight wrapper to Log::Any. Connecting a Log::Any::Adapter should be performed prior to logging the first log message, otherwise nothing will happen, just like with Log::Any.</p>
<p>The logger needs to be setup before using the logger, which could happen in the main application:</p>

<pre>    package main;
    use Log::Any::Adapter;
    use Log::Log4perl;
    Log::Any::Adapter-&gt;set('Log4perl');
    Log::Log4perl::init('./log4perl.conf');
    my $app = MyApp::View-&gt;new;
    $app-&gt;something();  # will print debug and error messages
</pre>
<p>with log4perl.conf like:</p>

<pre>    log4perl.rootLogger=DEBUG,OUT
    log4perl.appender.OUT=Log::Log4perl::Appender::Screen
    log4perl.appender.OUT.stderr=1
    log4perl.appender.OUT.utf8=1
    log4perl.appender.OUT.layout=PatternLayout
    log4perl.appender.OUT.layout.ConversionPattern=%d [%P] - %p %l time=%r : %m%n
</pre>
<p>See Log::Log4perl for more configuration options and selecting which messages to log and which not.</p> <h2>CATMANDU COMMAND LINE</h2>
<p>When using the catmandu command line, the logger can be activated using the -D option on all Catmandu commands:</p>

<pre>     $ catmandu -D convert JSON to YAML &lt; data.json
     $ catmandu -D export MongoDB --database-name items --bag
</pre>
<p>The log4perl configuration for the &quot;catmandu&quot; command line must be defined in a 'catmandu.yml' configuration file:</p>

<pre>     $ cat catmandu.yml
     log4perl: |
       log4perl.rootLogger=DEBUG,OUT
       log4perl.appender.OUT=Log::Log4perl::Appender::Screen
       log4perl.appender.OUT.stderr=1
       log4perl.appender.OUT.utf8=1
       log4perl.appender.OUT.layout=PatternLayout
       log4perl.appender.OUT.layout.ConversionPattern=%d [%P] - %p %l time=%r : %m%n
</pre>
<p>The &quot;log4perl&quot; section can point to an inline log4perl configuration or a filename containing the configuration.</p>
<p>See Catmandu::Fix::log how to include log messages in the Catmandu::Fix language.</p> <h2>ACCESSORS</h2> <h3>log</h3>
<p>The &quot;log&quot; attribute holds the Log::Any::Adapter object that implements all logging methods for the defined log levels, such as &quot;debug&quot; or &quot;error&quot;.</p>

<pre>    package MyApp::View::JSON;
    extends 'MyApp::View';
    with 'Catmandu::Logger';
    sub bar {
        $self-&gt;log-&gt;info(&quot;Everything fine so far&quot;);   # logs a info message
        $self-&gt;log-&gt;debug(&quot;Something is fishy here&quot;); # logs a debug message
    }
</pre>
<p>Your package automatically has a logging category of MyApp::View::JSON. Use lines like:</p>

<pre>    log4perl.logger.MyApp::View::JSON=DEBUG,STDOUT
</pre>
<p>or</p>

<pre>    log4perl.logger.MyApp::View=DEBUG,STDOUT
</pre>
<p>or</p>

<pre>    log4perl.logger.MyApp=DEBUG,STDOUT
</pre>
<p>for specialized logging for your application.</p> <h3>log_category</h3>
<p>Default is the class name.</p> <h2>SEE ALSO</h2>
<p>Log::Any</p>
