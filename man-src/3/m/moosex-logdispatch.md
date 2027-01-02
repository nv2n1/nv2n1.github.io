---
title: "MooseX::LogDispatch(3)"
name: "moosex-logdispatch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-logdispatch/"
description: "MooseX::LogDispatch – A Logging Role for Moose"
---

<p>MooseX::LogDispatch – A Logging Role for Moose</p> <h2>VERSION</h2>
<p>This document describes MooseX::LogDispatch version 1.1000</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp;
 use Moose;
 with 'MooseX::LogDispatch';
 # or
 # with 'MooseX::LogDispatch::Levels'
    
 # This is optional. Will log to screen if not provided
 has log_dispatch_conf =&gt; (
   is =&gt; 'ro',
   lazy =&gt; 1,
   default =&gt; sub {
     my $self = shift;
     My::Configurator-&gt;new( # &lt;- you write this class!
         file =&gt; $self-&gt;log_file,
         debug =&gt; $self-&gt;debug,
     );
          
   }
 );
 # This is the same as the old FileBased config parameter to the role. If you
 # prefer you could name the attribute 'config_filename' instead.
 has log_dispatch_conf =&gt; (
   is =&gt; 'ro',
   lazy =&gt; 1,
   default =&gt; "/path/to/my/logger.conf"
 );
 # Here's another variant, using a Log::Dispatch::Configurator-style 
 #  hashref to configure things without an explicit subclass
 has log_dispatch_conf =&gt; (
   is =&gt; 'ro',
   isa =&gt; 'HashRef',
   lazy =&gt; 1,
   required =&gt; 1,
   default =&gt; sub {
     my $self = shift;
     return $self-&gt;debug ?
        {
          class     =&gt; 'Log::Dispatch::Screen',
          min_level =&gt; 'debug',
          stderr    =&gt; 1,
          format    =&gt; '[%p] %m at %F line %L%n',
        }
        : {
            class     =&gt; 'Log::Dispatch::Syslog',
            min_level =&gt; 'info',
            facility  =&gt; 'daemon',
            ident     =&gt; $self-&gt;daemon_name,
            format    =&gt; '[%p] %m',
        };
    },
 );
 sub foo { 
   my ($self) = @_;
   $self-&gt;logger-&gt;debug("started foo");
   ....
   $self-&gt;logger-&gt;debug('ending foo');
 }</code></pre><h2>DESCRIPTION</h2>
<p>Log::Dispatch role for use with your Moose classes.</p> <h2>ACCESSORS</h2> <h3>logger</h3>
<p>This is the main Log::Dispatch::Config object that does all the work. It has methods for each of the log levels, such as &quot;debug&quot; or &quot;error&quot;.</p> <h3>log_dispatch_conf</h3>
<p>This is an optional attribute you can give to your class. If you define it as a hashref value, that will be interpreted in the style of the configuration hashrefs documented in Log::Dispatch::Config documents where they show examples of using a PLUGGABLE CONFIGURATOR for pluggable configuration.</p>
<p>You can also gain greater flexibility by defining your own complete Log::Dispatch::Configurator subclass and having your &quot;log_dispatch_config&quot; attribute be an instance of this class.</p>
<p>If this attribute has a value of a string, it will be taken to by the path to a config file for Log::Dispatch::Configurator::AppConfig.</p>
<p>By lazy-loading this attribute (&quot;lazy =&gt; 1&quot;), you can have the configuration determined at runtime. This is nice if you want to change your log format and/or destination at runtime based on things like MooseX::Getopt / MooseX::Daemonize parameters.</p>
<p>If you don't provide this attribute, we'll default to sending everything to the screen in a reasonable debugging format.</p> <h3>use_logger_singleton</h3>
<p>If this attribute has a true value, and Log::Dispatch::Config has a configured log instance, this will be used in preference to anything set via &quot;log_dispatch_config&quot;.</p>
<p>The main use for this attribute is when you want to use this module in another library module - i.e. the consumer of this role is not the end user. Setting this attribute to true makes it much easier for the end user to configure logging.</p>
<p>Note: If you are using a class consuming this one as a role, and plan on reinstantiating that class, its probably a good idea to set this to 1 to avoid errors.</p> <h2>SEE ALSO</h2>
<p>MooseX::LogDispatch::Levels, Log::Dispatch::Configurator, Log::Dispatch::Config, Log::Dispatch.</p> <h2>DEPRECATION NOTICE</h2>
<p>The old &quot;with Logger(...)&quot; style has been deprecated in favour of just using one of two roles and making the config much more flexible. As of version 1.2000 of this module, attempting to use it will make your code die.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests to &quot;bug-moosex-logdispatch@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p>
<p>Or come bother us in &quot;#moose&quot; on &quot;irc.perl.org&quot;.</p> <h2>AUTHOR</h2>
<p>Ash Berlin &quot;&lt;ash@cpan.org&gt;&quot; v1.2000 fixes by Mike Whitaker &quot;&lt;penfold@cpan.org&gt;&quot;</p>
<p>Based on work by Chris Prather &quot;&lt;perigrin@cpan.org&gt;&quot;</p>
<p>Thanks to Brandon Black &quot;&lt;blblack@gmail.com&gt;&quot; for showing me a much nicer way to configure things.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Some development sponsored by Takkle Inc.</p>
<p>Copyright (c) 2007, Ash Berlin &quot;&lt;ash@cpan.org&gt;&quot;. Some rights reserved.</p>
<p>Copyright (c) 2007, Chris Prather &quot;&lt;perigrin@cpan.org&gt;&quot;. Some rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
