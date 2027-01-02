---
title: "Log::Dispatch::Configurator::Any(3)"
name: "log-dispatch-configurator-any"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-configurator-any/"
description: "Log::Dispatch::Configurator::Any – Configurator implementation with Config::Any"
---

<p>Log::Dispatch::Configurator::Any – Configurator implementation with Config::Any</p> <h2>VERSION</h2>
<p>version 1.122640</p> <h2>PURPOSE</h2>
<p>Use this module in combination with Log::Dispatch::Config to allow many formats of configuration file to be loaded, via the Config::Any module.</p> <h2>SYNOPSIS</h2>
<p>In the traditional Log::Dispatch::Config way:</p><pre><code> use Log::Dispatch::Config; # loads Log::Dispatch
 use Log::Dispatch::Configurator::Any;
  
 my $config = Log::Dispatch::Configurator::Any-&gt;new('log.yml');
 Log::Dispatch::Config-&gt;configure($config);
  
 # nearby piece of code
 my $log = Log::Dispatch::Config-&gt;instance;
 $log-&gt;alert('Hello, world!');</code></pre><p>Alternatively, without a config file on disk:</p><pre><code> use Log::Dispatch::Config; # loads Log::Dispatch
 use Log::Dispatch::Configurator::Any;
  
 my $confhash = {
     dispatchers =&gt; ['screen]',
     screen = {
         class =&gt; 'Log::Dispatch::Screen',
         min_level =&gt; 'debug',
     },
 };
  
 my $config = Log::Dispatch::Configurator::Any-&gt;new($confhash);
 Log::Dispatch::Config-&gt;configure($config);
  
 # nearby piece of code
 my $log = Log::Dispatch::Config-&gt;instance;
 $log-&gt;alert('Hello, world!');</code></pre><h2>DESCRIPTION</h2>
<p>Log::Dispatch::Config is a wrapper for Log::Dispatch and provides a way to configure Log::Dispatch objects with configuration files. Somewhat like a lite version of log4j and Log::Log4perl it allows multiple log destinations. The standard configuration file format for Log::Dispatch::Config is AppConfig.</p>
<p>This module plugs in to Log::Dispatch::Config and allows the use of other file formats, in fact any format supported by the Config::Any module. As a bonus you can also pass in a configuration data structure instead of a file name.</p> <h2>USAGE</h2>
<p>Follow the examples in the &quot;SYNOPSIS&quot;. If you are using an external configuration file, be aware that you are required to use a filename extension (e.g. &quot;.yml&quot; for YAML).</p>
<p>Below are a couple of tips and tricks you may find useful.</p> <h3>Fall-back default config</h3>
<p>Being able to use a configuration data structre instead of a file on disk is handy when you want to provide application defaults which the user then replaces with their own settings. For example you could have the following:</p>

<pre> my $defaults = {
     dispatchers =&gt; ['screen'],
     screen =&gt; {
         class     =&gt; 'Log::Dispatch::Screen',
         min_level =&gt; 'debug',
     },
 };
  
 my $config_file = '/etc/myapp_logging.conf';
 my $config = $ENV{MYAPP_LOGGING_CONFIG} || $ARGV[0] ||
     ( -e $config_file ? $config_file : $defaults);
 
 Log::Dispatch::Config-&gt;configure_and_watch(
     Log::Dispatch::Configurator::Any-&gt;new($config) );
 my $dispatcher = Log::Dispatch::Config-&gt;instance;
</pre>
<p>With the above code, your application will check for a filename in an environment variable, then a filename as a command line argument, then check for a file on disk, and finally use its built-in defaults.</p> <h3>Dealing with a &quot;dispatchers&quot; list</h3>
<p>Log::Dispatch::Config requires that a global setting &quot;dispatchers&quot; have a list value (i.e. your list of dispatchers). A few config file formats do not support list values at all, or list values at the global level (two examples being Config::Tiny and Config::General).</p>
<p>This module allows you to have a small grace when there is only one dispatcher in use. Write the configuration file normally, and the single-item &quot;dispatchers&quot; value will automatically be promoted to a list. In other words:</p>

<pre> # myapp.ini
 dispatchers = screen
 
 # this becomes a config of:
 $config = { dispatchers =&gt; 'screen', ... };
 
 # so this module promotes it to:
 $config = { dispatchers =&gt; ['screen'], ... };
</pre>
<p>If you want more than one dispatcher, you then need to use a config file format which supports these lists natively, I'm afraid. A good suggestion might be YAML.</p> <h2>THANKS</h2>
<p>My thanks to &quot;miyagawa&quot; for writing Log::Dispatch::Config, from where I also took some tests. Also thanks to Florian Merges for his YAML Configurator, which was a useful example and saved me much time.</p> <h2>AUTHOR</h2>
<p>Oliver Gorwits &lt;oliver@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by University of Oxford.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
