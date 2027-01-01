---
title: "Log::Any::Adapter::Development(3)"
name: "log-any-adapter-development"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any-adapter-development/"
description: "Log::Any::Adapter::Development – Manual for developing new Log::Any adapters"
---

<p>Log::Any::Adapter::Development – Manual for developing new Log::Any adapters</p> <h2>VERSION</h2>
<p>version 1.720</p> <h2>SYNOPSIS</h2>
<p>The adapter module:</p><pre><code>   package Log::Any::Adapter::YAL;
   use strict;
   use warnings;
   use Log::Any::Adapter::Util ();
   use base qw(Log::Any::Adapter::Base);
   # Optionally initialize object, e.g. for delegation
   #
   sub init {
       my ($self) = @_;
       $self-&gt;{attr} = ...;
   }
   # Create logging methods: debug, info, etc.
   #
   foreach my $method ( Log::Any::Adapter::Util::logging_methods() ) {
       no strict 'refs';
       *$method = sub { ... };
   }
   # or, support structured logging instead
   sub structured {
       my ($self, $level, $category, @args) = @_;
       # ... process and log all @args
   }
   # Create detection methods: is_debug, is_info, etc.
   #
   foreach my $method ( Log::Any::Adapter::Util::detection_methods() ) {
       no strict 'refs';
       *$method = sub { ... };
   }</code></pre><p>and the application:</p><pre><code>   Log::Any-&gt;set_adapter('YAL');</code></pre><h2>DESCRIPTION</h2>
<p>This document describes how to implement a new Log::Any adapter.</p>
<p>The easiest way to start is to look at the source of existing adapters, such as Log::Any::Adapter::Log4perl and Log::Any::Adapter::Dispatch.</p> <h2>NAMING</h2>
<p>If you are going to publicly release your adapter, call it 'Log::Any::Adapter::<i>something</i>' so that users can use it with</p>

<pre>    Log::Any-&gt;set_adapter(I&lt;something&gt;);
</pre>
<p>If it's an internal driver, you can call it whatever you like and use it like</p>

<pre>    Log::Any-&gt;set_adapter('+My::Log::Adapter');
</pre> <h2>BASE CLASS</h2>
<p>All adapters must directly or indirectly inherit from Log::Any::Adapter::Base.</p> <h2>LOG LEVELS</h2>
<p>Log::Any supports the following log levels:</p>
<ul> <li>trace</li> <li>debug</li> <li>info</li> <li>notice</li> <li>warning</li> <li>error</li> <li>critical</li> <li>alert</li> <li>emergency</li>
</ul>
<p>If the logging mechanism used by your adapter supports different levels, it's your responsibility to map them appropriately when you implement the logging and detection methods described below. For example, if your mechanism only supports &quot;debug&quot;, &quot;normal&quot; and &quot;fatal&quot; levels, you might map the levels like this:</p>
<ul> <li>debug: trace, debug</li> <li>normal: info, notice, warning</li> <li>fatal: error, critical, alert, emergency</li>
</ul> <h2>METHODS</h2> <h3>Constructor</h3>
<p>The constructor (&quot;new&quot;) is provided by Log::Any::Adapter::Base. It will:</p>
<ul> <li>place any adapter arguments into a hash, along with the category</li> <li>bless the hash into your subclass</li> <li>call &quot;init&quot; which may be optionally provided by your subclass</li>
</ul>
<p>At this point, overriding the default constructor is not supported. Hopefully it will not be needed.</p>
<p>The constructor is called whenever a log object is requested. e.g. If the application initializes Log::Any like so:</p>

<pre>    Log::Any-&gt;set_adapter('Log::YAL', yal_object =&gt; $yal, depth =&gt; 3);
</pre>
<p>and then a class requests a logger like so:</p>

<pre>    package Foo;
    use Log::Any qw($log);
</pre>
<p>Then $log will be populated with the return value of:</p>

<pre>    Log::Any::Adapter::Yal-&gt;new(yal_object =&gt; $yal, depth =&gt; 3, category =&gt; 'Foo');
</pre>
<p>This is memoized, so if the same category should be requested again (e.g. through a separate &quot;get_logger&quot; call, the same object will be returned. Therefore, you should try to avoid anything non-deterministic in your &quot;init&quot; function.</p> <h3>Logging methods</h3>
<p>The following methods have no default implementation, and MUST be defined by your subclass, unless your adapter supports &quot;Structured logging&quot;:</p>
<ul> <li>trace ($msg)</li> <li>debug ($msg)</li> <li>info ($msg)</li> <li>notice ($msg)</li> <li>warning ($msg)</li> <li>error ($msg)</li> <li>critical ($msg)</li> <li>alert ($msg)</li> <li>emergency ($msg)</li>
</ul>
<p>These methods must log a message at the specified level.</p>
<p>To help generate these methods programmatically, you can get a list of the sub names with the Log::Any::Adapter::Util::logging_methods function.</p> <h3>Log-level detection methods (required)</h3>
<p>The following methods have no default implementation, and MUST be defined by your subclass:</p>
<ul> <li>is_trace ()</li> <li>is_debug ()</li> <li>is_info ()</li> <li>is_notice ()</li> <li>is_warning ()</li> <li>is_error ()</li> <li>is_critical ()</li> <li>is_alert ()</li> <li>is_emergency ()</li>
</ul>
<p>These methods must return a boolean indicating whether the specified level is active, i.e. whether the adapter is listening for messages of that level.</p>
<p>To help generate these methods programmatically, you can get a list of the sub names with the Log::Any::Adapter::Util::detection_methods function.</p> <h3>Structured logging</h3>
<p>Your adapter can choose to receive structured data instead of a string. In this case, instead of implementing all the &quot;Logging methods&quot;, you define a single method called &quot;structured&quot;. The method receives the log level, the category, and all arguments that were passed to the logging function, so be prepared to not only handle strings, but also hashrefs, arrayrefs, coderefs, etc.</p> <h3>Aliases</h3>
<p>Aliases (e.g. &quot;err&quot; for &quot;error&quot;) are handled by Log::Any::Proxy and will call the corresponding real name in your adapter class. You do not need to implement them in your adapter.</p> <h3>Optional methods</h3>
<p>The following methods have no default implementation but MAY be provided by your subclass:</p>
<dl> 
<dt>init</dt> 
<dd>This is called after the adapter object is created and blessed into your class. Perform any necessary validation or initialization here. For example, you would use &quot;init&quot; to create a logging object for delegation, or open a file or socket, etc.</dd>
</dl> <h3>Support methods</h3>
<p>The following Log::Any::Adapter::Base method may be useful for defining adapters via delegation:</p>
<dl> 
<dt>delegate_method_to_slot ($slot, $method, $adapter_method)</dt> 
<dd>Handle the specified $method by calling $adapter_method on the object contained in &quot;$self-&gt;{$slot}&quot;. <p>See Log::Any::Adapter::Dispatch and Log::Any::Adapter::Log4perl for examples of usage.</p> </dd>
</dl>
<p>The following Log::Any::Adapter::Util functions give you a list of methods that you need to implement. You can get logging methods, detection methods or both:</p>
<ul> <li>Log::Any::Adapter::Util::logging_methods</li> <li>Log::Any::Adapter::Util::detection_methods</li> <li>Log::Any::Adapter::Util::logging_and_detection_methods</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Doug Bell &lt;preaction@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>Stephen Thirlwall &lt;sdt@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Jonathan Swartz, David Golden, and Doug Bell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
