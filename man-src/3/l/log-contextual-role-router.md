---
title: "Log::Contextual::Role::Router(3)"
name: "log-contextual-role-router"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-contextual-role-router/"
description: "Log::Contextual::Role::Router – Abstract interface between loggers and logging code blocks"
---

<p>Log::Contextual::Role::Router – Abstract interface between loggers and logging code blocks</p> <h2>VERSION</h2>
<p>version 0.009001</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Log::Router;
  use Moo;
  use Log::Contextual::SimpleLogger;
  with 'Log::Contextual::Role::Router';
  has logger =&gt; (is =&gt; 'lazy');
  sub _build_logger {
    return Log::Contextual::SimpleLogger-&gt;new({ levels_upto =&gt; 'debug' });
  }
  sub before_import {
    my ($self, %export_info) = @_;
    my $exporter = $export_info{exporter};
    my $target = $export_info{target};
    print STDERR "Package '$target' will import from '$exporter'\n";
  }
  sub after_import {
    my ($self, %export_info) = @_;
    my $exporter = $export_info{exporter};
    my $target = $export_info{target};
    print STDERR "Package '$target' has imported from '$exporter'\n";
  }
  sub handle_log_request {
    my ($self, %message_info) = @_;
    my $log_code_block = $message_info{message_sub};
    my $args = $message_info{message_args};
    my $log_level_name = $message_info{message_level};
    my $logger = $self-&gt;logger;
    my $is_active = $logger-&gt;can("is_${log_level_name}");
    return unless defined $is_active &amp;&amp; $logger-&gt;$is_active;
    my $log_message = $log_code_block-&gt;(@$args);
    $logger-&gt;$log_level_name($log_message);
  }
  package MyApp::Log::Contextual;
  use Moo;
  use MyApp::Log::Router;
  extends 'Log::Contextual';
  #This example router is a singleton
  sub router {
    our $Router ||= MyApp::Log::Router-&gt;new
  }
  package main;
  use strict;
  use warnings;
  use MyApp::Log::Contextual qw(:log);
  log_info { "Hello there" };</code></pre><h2>DESCRIPTION</h2>
<p>Log::Contextual has three parts</p>
<dl> 
<dt>Export manager and logging method generator</dt> 
<dd>These tasks are handled by the &quot;Log::Contextual&quot; package.</dd> 
<dt>Logger selection and invocation</dt> 
<dd>The logging functions generated and exported by Log::Contextual call a method on an instance of a log router object which is responsible for invoking any loggers that should get an opportunity to receive the log message. The &quot;Log::Contextual::Router&quot; class implements the <b>set_logger()</b> and <b>with_logger()</b> functions as well as uses the arg_ prefixed functions to configure itself and provide the standard &quot;Log::Contextual&quot; logger selection API.</dd> 
<dt>Log message formatting and output</dt> 
<dd>The logger objects themselves accept or reject a log message at a certain log level with a guard method per level. If the logger is going to accept the log message the router is then responsible for executing the log message code block and passing the generated message to the logging object's log method.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>before_import($self, %import_info)</dt> 
 
<dt>after_import($self, %import_info)</dt> 
<dd>These two required methods are called with identical arguments at two different places during the import process. The <b>before_import()</b> method is invoked prior to the logging subroutines being exported into the target package and <b>after_import()</b> is called when the export is completed but before control returns to the package that imported the API. <p>The arguments are passed as a hash with the following keys:</p> </dd>
</dl> <dl> 
<dt>exporter</dt> 
<dd>This is the name of the package that has been imported. It can also be 'Log::Contextual' itself. In the case of the synopsis the value for exporter would be 'MyApp::Log::Contextual'.</dd> 
<dt>target</dt> 
<dd>This is the package name that is importing the logging API. In the case of the synopsis the value would be 'main'.</dd> 
<dt>arguments</dt> 
<dd>This is a hash reference containing the configuration values that were provided for the import. The key is the name of the configuration item that was specified without the leading hyphen ('-'). For instance if the logging API is imported as follows  <pre>  use Log::Contextual qw( :log ), -logger =&gt; Custom::Logger-&gt;new({ levels =&gt; [qw( debug )] });
    </pre> <p>then $import_info{arguments}-&gt;{logger} would contain that instance of Custom::Logger.</p> </dd>
</dl> 
<dl> 
<dt>handle_log_request($self, %message_info)</dt> 
<dd>This method is called by &quot;Log::Contextual&quot; when a log event happens. The arguments are passed as a hash with the following keys</dd>
</dl> <dl> 
<dt>exporter</dt> 
<dd>This is the name of the package that created the logging methods used to generate the log event.</dd> 
<dt>caller_package</dt> 
<dd>This is the name of the package that the log event has happened inside of.</dd> 
<dt>caller_level</dt> 
<dd>This is an integer that contains the value to pass to <b>caller()</b> that will provide information about the location the log event was created at.</dd> 
<dt>log_level</dt> 
<dd>This is the name of the log level associated with the log event.</dd> 
<dt>message_sub</dt> 
<dd>This is the message generating code block associated with the log event passed as a code reference. If the logger accepts the log request the router should execute the code reference to create the log message and then pass the message as a string to the logger.</dd> 
<dt>message_args</dt> 
<dd>This is an array reference that contains the arguments given to the message generating code block. When invoking the message generator it will almost certainly be expecting these argument values as well.</dd>
</dl>  <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/haarg/Log-Contextual/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
