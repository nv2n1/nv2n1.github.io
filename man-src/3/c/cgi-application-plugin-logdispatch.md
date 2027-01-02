---
title: "CGI::Application::Plugin::LogDispatch(3)"
name: "cgi-application-plugin-logdispatch"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-logdispatch/"
description: "CGI::Application::Plugin::LogDispatch – Add Log::Dispatch support to CGI::Application"
---

<p>CGI::Application::Plugin::LogDispatch – Add Log::Dispatch support to CGI::Application</p> <h2>SYNOPSIS</h2>
<pre><code> package My::App;
 use CGI::Application::Plugin::LogDispatch;
 sub cgiapp_init {
   my $self = shift;
   # calling log_config is optional as
   # some simple defaults will be used
   $self-&gt;log_config(
     LOG_DISPATCH_MODULES =&gt; [ 
       {    module =&gt; 'Log::Dispatch::File',
              name =&gt; 'debug',
          filename =&gt; '/tmp/debug.log',
         min_level =&gt; 'debug',
       },
     ]
   );
 }
 sub myrunmode {
   my $self = shift;
   $self-&gt;log-&gt;info('Information message');
   $self-&gt;log-&gt;debug('Debug message');
 }
 - or as a class based singleton -
 package My::App;
 use CGI::Application::Plugin::LogDispatch (
   LOG_DISPATCH_MODULES =&gt; [ 
     {    module =&gt; 'Log::Dispatch::File',
            name =&gt; 'debug',
        filename =&gt; '/tmp/debug.log',
       min_level =&gt; 'debug',
     },
   ]
 );
 My::App-&gt;log-&gt;info('Information message');
 sub myrunmode {
   my $self = shift;
   $self-&gt;log-&gt;info('This also works');
 }</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Application::Plugin::LogDispatch adds logging support to your CGI::Application modules by providing a Log::Dispatch dispatcher object that is accessible from anywhere in the application.</p>
<p>If you have CGI::Application::Plugin::DevPopup installed, a &quot;Log Entries&quot; report is added to the popup window, containing all of the entries that were logged during the execution of the runmode.</p> <h2>METHODS</h2> <h3>log</h3>
<p>This method will return the current Log::Dispatch dispatcher object. The Log::Dispatch object is created on the first call to this method, and any subsequent calls will return the same object. This effectively creates a singleton log dispatcher for the duration of the request. If &quot;log_config&quot; has not been called before the first call to &quot;log&quot;, then it will choose some sane defaults to create the dispatcher object (the exact default values are defined below).</p>

<pre>  # retrieve the log object
  my $log = $self-&gt;log;
  $log-&gt;warning(&quot;something's not right!&quot;);
  $log-&gt;emergency(&quot;It's all gone pear shaped!&quot;);
 
  - or -
 
  # use the log object directly
  $self-&gt;log-&gt;debug(Data::Dumper::Dumper(\%hash));
  - or - 
  # if you configured it as a singleton
  My::App-&gt;log-&gt;debug('This works too');
</pre> <h3>log_config</h3>
<p>This method can be used to customize the functionality of the CGI::Application::Plugin::LogDispatch module. Calling this method does not mean that a new Log::Dispatch object will be immediately created. The log object will not be created until the first call to $self-&gt;log.</p>
<p>The recommended place to call &quot;log_config&quot; is in the &quot;cgiapp_init&quot; stage of CGI::Application. If this method is called after the log object has already been accessed, then it will die with an error message.</p>
<p>If this method is not called at all then a reasonable set of defaults will be used (the exact default values are defined below).</p>
<p>The following parameters are accepted:</p>
<dl> 
<dt>LOG_DISPATCH_OPTIONS</dt> 
<dd>This allows you to customize how the Log::Dispatch object is created by providing a hash of options that will be passed to the Log::Dispatch constructor. Please see the documentation for Log::Dispatch for the exact syntax of the parameters. Surprisingly enough you will usually not need to use this option, instead look at the LOG_DISPATCH_MODULES option.  <pre> LOG_DISPATCH_OPTIONS =&gt; {
      callbacks =&gt; sub { my %h = @_; return time().': '.$h{message}; },
 }
    </pre> </dd> 
<dt>LOG_DISPATCH_MODULES</dt> 
<dd>This option allows you to specify the Log::Dispatch::* modules that you wish to use to log messages. You can list multiple dispatch modules, each with their own set of options. Format the options in an array of hashes, where each hash contains the options for the Log::Dispatch:: module you are configuring and also include a 'module' parameter containing the name of the dispatch module. See below for an example. You can also add an 'append_newline' option to automatically append a newline to each log entry for this dispatch module (this option is not needed if you already specified the APPEND_NEWLINE option listed below which will add a newline for all dispatch modules).  <pre> LOG_DISPATCH_MODULES =&gt; [ 
   {         module =&gt; 'Log::Dispatch::File',
               name =&gt; 'messages',
           filename =&gt; '/tmp/messages.log',
          min_level =&gt; 'info',
     append_newline =&gt; 1
   },
   {         module =&gt; 'Log::Dispatch::Email::MailSend',
               name =&gt; 'email',
                 to =&gt; [ qw(foo@bar.com bar@baz.org ) ],
             subject =&gt; 'Oh No!!!!!!!!!!',
          min_level =&gt; 'emerg'
   }
 ]
    </pre> </dd> 
<dt>APPEND_NEWLINE</dt> 
<dd>By default Log::Dispatch does not append a newline to the end of the log messages. By setting this option to a true value, a newline character will automatically be added to the end of the log message.  <pre> APPEND_NEWLINE =&gt; 1
    </pre> </dd> 
<dt>LOG_METHOD_EXECUTION (EXPERIMENTAL)</dt> 
<dd>This option will allow you to log the execution path of your program. Set LOG_METHOD_EXECUTION to a list of all the modules you want to be logged. This will automatically send a debug message at the start and end of each method/function that is called in the modules you listed. The parameters passed, and the return value will also be logged. This can be useful by tracing the program flow in the logfile without having to resort to the debugger.  <pre> LOG_METHOD_EXECUTION =&gt; [qw(__PACKAGE__ CGI::Application CGI)],
    </pre> <p>WARNING: This hasn't been heavily tested, although it seems to work fine for me. Also, a closure is created around the log object, so some care may need to be taken when using this in a persistent environment like mod_perl. This feature depends on the Sub::WrapPackages module.</p> </dd>
</dl> <h3>DEFAULT OPTIONS</h3>
<p>The following example shows what options are set by default (ie this is what you would get if you do not call log_config). A single Log::Dispatch::Screen module that writes error messages to STDERR with a minimum log level of debug.</p>

<pre> $self-&gt;log_config(
   LOG_DISPATCH_MODULES =&gt; [ 
     {        module =&gt; 'Log::Dispatch::Screen',
                name =&gt; 'screen',
              stderr =&gt; 1,
           min_level =&gt; 'debug',
      append_newline =&gt; 1
     }
   ],
 );
</pre>
<p>Here is a more customized example that uses two file appenders, and an email gateway. Here all debug messages are sent to /tmp/debug.log, and all messages above are sent to /tmp/messages.log. Also, any emergency messages are emailed to foo@bar.com and bar@baz.org.</p>

<pre> $self-&gt;log_config(
   LOG_DISPATCH_MODULES =&gt; [ 
     {    module =&gt; 'Log::Dispatch::File',
            name =&gt; 'debug',
        filename =&gt; '/tmp/debug.log',
       min_level =&gt; 'debug',
       max_level =&gt; 'debug'
     },
     {    module =&gt; 'Log::Dispatch::File',
            name =&gt; 'messages',
        filename =&gt; '/tmp/messages.log',
       min_level =&gt; 'info'
     },
     {    module =&gt; 'Log::Dispatch::Email::MailSend',
            name =&gt; 'email',
              to =&gt; [ qw(foo@bar.com bar@baz.org ) ],
          subject =&gt; 'Oh No!!!!!!!!!!',
       min_level =&gt; 'emerg'
     }
   ],
   APPEND_NEWLINE =&gt; 1,
 );
</pre> <h2>EXAMPLE</h2>
<p>In a CGI::Application module:</p>

<pre>  # configure the log modules once during the init stage
  sub cgiapp_init {
    my $self = shift;
 
    # Configure the session
    $self-&gt;log_config(
      LOG_DISPATCH_MODULES =&gt; [ 
        {    module =&gt; 'Log::Dispatch::File',
               name =&gt; 'messages',
           filename =&gt; '/tmp/messages.log',
          min_level =&gt; 'error'
        },
        {    module =&gt; 'Log::Dispatch::Email::MailSend',
               name =&gt; 'email',
                 to =&gt; [ qw(foo@bar.com bar@baz.org ) ],
             subject =&gt; 'Oh No!!!!!!!!!!',
          min_level =&gt; 'emerg'
        }
      ],
      APPEND_NEWLINE =&gt; 1,
    );
 
  }
 
  sub cgiapp_prerun {
    my $self = shift;
 
    $self-&gt;log-&gt;debug(&quot;Current runmode:  &quot;.$self-&gt;get_current_runmode);
  }
 
  sub my_runmode {
    my $self = shift;
    my $log  = $self-&gt;log;
    if ($ENV{'REMOTE_USER'}) {
      $log-&gt;info(&quot;user &quot;.$ENV{'REMOTE_USER'});
    }
    # etc...
  }
</pre> <h2>SINGLETON SUPPORT</h2>
<p>This module can be used as a singleton object. This means that when the object is created, it will remain accessible for the duration of the process. This can be useful in persistent environments like mod_perl and PersistentPerl, since the object only has to be created one time, and will remain in memory across multiple requests. It can also be useful if you want to setup a DIE handler, or WARN handler, since you will not have access to the $self object.</p>
<p>To use this module as a singleton you need to provide all configuration parameters as options to the use statement. The use statement will accept all the same parameters that the log_config method accepts, so see the documentation above for more details.</p>
<p>When creating the singleton, the log object will be saved in the namespace of the module that created it. The singleton will also be inherited by any subclasses of this module.</p>
<p>NOTE: Singleton support requires the Class::ISA module which is not installed automatically by this module.</p> <h2>SINGLETON EXAMPLE</h2>
<pre>  package My::App;
  
  use base qw(CGI::Application);
  use CGI::Application::Plugin::LogDispatch(
      LOG_DISPATCH_MODULES =&gt; [ 
        {    module =&gt; 'Log::Dispatch::File',
               name =&gt; 'messages',
           filename =&gt; '/tmp/messages.log',
          min_level =&gt; 'error'
        },
      ],
      APPEND_NEWLINE =&gt; 1,
    );
 
  }
 
  sub cgiapp_prerun {
    my $self = shift;
 
    $self-&gt;log-&gt;debug(&quot;Current runmode:  &quot;.$self-&gt;get_current_runmode);
  }
 
  sub my_runmode {
    my $self = shift;
    my $log  = $self-&gt;log;
    if ($ENV{'REMOTE_USER'}) {
      $log-&gt;info(&quot;user &quot;.$ENV{'REMOTE_USER'});
    }
    # etc...
  }
  package My::App::Subclass;
  use base qw(My::App);
  # Setup a die handler that uses the logger
  $SIG{__DIE__} = sub { My::App::Subclass-&gt;log-&gt;emerg(@_); CORE::die(@_); };
  sub my_other_runmode {
    my $self = shift;
    $self-&gt;log-&gt;info(&quot;This will log to the logger configured in My::App&quot;);
  }
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-cgi-application-plugin-logdispatch@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SEE ALSO</h2>
<p>CGI::Application, Log::Dispatch, Log::Dispatch::Screen, Sub::WrapPackages, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2004 Cees Hek &lt;ceeshek@gmail.com&gt;</p>
<p>This library is free software. You can modify and or distribute it under the same terms as Perl itself.</p>
