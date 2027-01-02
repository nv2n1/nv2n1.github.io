---
title: "Log::Contextual(3)"
name: "log-contextual"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-contextual/"
description: "Log::Contextual – Simple logging interface with a contextual log"
---

<p>Log::Contextual – Simple logging interface with a contextual log</p> <h2>VERSION</h2>
<p>version 0.009001</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Contextual qw( :log :dlog set_logger with_logger );
  use Log::Contextual::SimpleLogger;
  use Log::Log4perl ':easy';
  Log::Log4perl-&gt;easy_init($DEBUG);
  my $logger  = Log::Log4perl-&gt;get_logger;
  set_logger $logger;
  log_debug { 'program started' };
  sub foo {
    my $minilogger = Log::Contextual::SimpleLogger-&gt;new({
      levels =&gt; [qw( trace debug )]
    });
    my @args = @_;
    with_logger $minilogger =&gt; sub {
      log_trace { 'foo entered' };
      my ($foo, $bar) = Dlog_trace { "params for foo: $_" } @args;
      # ...
      slog_trace 'foo left';
    };
  }
  foo();</code></pre><p>Beginning with version 1.008 Log::Dispatchouli also works out of the box with "Log::Contextual":</p><pre><code>  use Log::Contextual qw( :log :dlog set_logger );
  use Log::Dispatchouli;
  my $ld = Log::Dispatchouli-&gt;new({
    ident     =&gt; 'slrtbrfst',
    to_stderr =&gt; 1,
    debug     =&gt; 1,
  });
  set_logger $ld;
  log_debug { 'program started' };</code></pre><h2>DESCRIPTION</h2>
<p>Major benefits:</p>
<ul> <li>Efficient <p>The default logging functions take blocks, so if a log level is disabled, the block will not run:</p>  <pre>  # the following won't run if debug is off
  log_debug { &quot;the new count in the database is &quot; . $rs-&gt;count };
    </pre> <p>Similarly, the &quot;D&quot; prefixed methods only &quot;Dumper&quot; the input if the level is enabled.</p> </li> <li>Handy <p>The logging functions return their arguments, so you can stick them in the middle of expressions:</p>  <pre>  for (log_debug { &quot;downloading:\n&quot; . join qq(\n), @_ } @urls) { ... }
    </pre> </li> <li>Generic <p>&quot;Log::Contextual&quot; is an interface for all major loggers. If you log through &quot;Log::Contextual&quot; you will be able to swap underlying loggers later.</p> </li> <li>Powerful <p>&quot;Log::Contextual&quot; chooses which logger to use based on user defined &quot;CodeRef&quot;s. Normally you don't need to know this, but you can take advantage of it when you need to later.</p> </li> <li>Scalable <p>If you just want to add logging to your basic application, start with Log::Contextual::SimpleLogger and then as your needs grow you can switch to Log::Dispatchouli or Log::Dispatch or Log::Log4perl or whatever else.</p> </li>
</ul>
<p>This module is a simple interface to extensible logging. It exists to abstract your logging interface so that logging is as painless as possible, while still allowing you to switch from one logger to another.</p>
<p>It is bundled with a really basic logger, Log::Contextual::SimpleLogger, but in general you should use a real logger instead. For something more serious but not overly complicated, try Log::Dispatchouli (see &quot;SYNOPSIS&quot; for example.)</p> <h2>A WORK IN PROGRESS</h2>
<p>This module is certainly not complete, but we will not break the interface lightly, so I would say it's safe to use in production code. The main result from that at this point is that doing:</p>

<pre>  use Log::Contextual;
</pre>
<p>will die as we do not yet know what the defaults should be. If it turns out that nearly everyone uses the &quot;:log&quot; tag and &quot;:dlog&quot; is really rare, we'll probably make &quot;:log&quot; the default. But only time and usage will tell.</p> <h2>IMPORT OPTIONS</h2>
<p>See &quot;SETTING DEFAULT IMPORT OPTIONS&quot; for information on setting these project wide.</p> <h3>-logger</h3>
<p>When you import this module you may use &quot;-logger&quot; as a shortcut for &quot;set_logger&quot;, for example:</p>

<pre>  use Log::Contextual::SimpleLogger;
  use Log::Contextual qw( :dlog ),
    -logger =&gt; Log::Contextual::SimpleLogger-&gt;new({ levels =&gt; [qw( debug )] });
</pre>
<p>sometimes you might want to have the logger handy for other stuff, in which case you might try something like the following:</p>

<pre>  my $var_log;
  BEGIN { $var_log = VarLogger-&gt;new }
  use Log::Contextual qw( :dlog ), -logger =&gt; $var_log;
</pre> <h3>-levels</h3>
<p>The &quot;-levels&quot; import option allows you to define exactly which levels your logger supports. So the default, &quot;[qw(debug trace warn info error fatal)]&quot;, works great for Log::Log4perl, but it doesn't support the levels for Log::Dispatch. But supporting those levels is as easy as doing</p>

<pre>  use Log::Contextual
    -levels =&gt; [qw( debug info notice warning error critical alert emergency )];
</pre> <h3>-package_logger</h3>
<p>The &quot;-package_logger&quot; import option is similar to the &quot;-logger&quot; import option except &quot;-package_logger&quot; sets the logger for the current package.</p>
<p>Unlike &quot;-default_logger&quot;, &quot;-package_logger&quot; cannot be overridden with &quot;set_logger&quot; or &quot;with_logger&quot;.</p>

<pre>  package My::Package;
  use Log::Contextual::SimpleLogger;
  use Log::Contextual qw( :log ),
    -package_logger =&gt; Log::Contextual::WarnLogger-&gt;new({
      env_prefix =&gt; 'MY_PACKAGE'
    });
</pre>
<p>If you are interested in using this package for a module you are putting on CPAN we recommend Log::Contextual::WarnLogger for your package logger.</p> <h3>-default_logger</h3>
<p>The &quot;-default_logger&quot; import option is similar to the &quot;-logger&quot; import option except &quot;-default_logger&quot; sets the <b>default</b> logger for the current package.</p>
<p>Basically it sets the logger to be used if &quot;set_logger&quot; is never called; so</p>

<pre>  package My::Package;
  use Log::Contextual::SimpleLogger;
  use Log::Contextual qw( :log ),
    -default_logger =&gt; Log::Contextual::WarnLogger-&gt;new({
      env_prefix =&gt; 'MY_PACKAGE'
    });
</pre> <h2>SETTING DEFAULT IMPORT OPTIONS</h2>
<p>Eventually you will get tired of writing the following in every single one of your packages:</p>

<pre>  use Log::Log4perl;
  use Log::Log4perl ':easy';
  BEGIN { Log::Log4perl-&gt;easy_init($DEBUG) }
  use Log::Contextual -logger =&gt; Log::Log4perl-&gt;get_logger;
</pre>
<p>You can set any of the import options for your whole project if you define your own &quot;Log::Contextual&quot; subclass as follows:</p>

<pre>  package MyApp::Log::Contextual;
  use parent 'Log::Contextual';
  use Log::Log4perl ':easy';
  Log::Log4perl-&gt;easy_init($DEBUG)
  sub arg_default_logger { $_[1] || Log::Log4perl-&gt;get_logger }
  sub arg_levels { [qw(debug trace warn info error fatal custom_level)] }
  sub default_import { ':log' }
  # or maybe instead of default_logger
  sub arg_package_logger { $_[1] }
  # and almost definitely not this, which is only here for completeness
  sub arg_logger { $_[1] }
</pre>
<p>Note the &quot;$_[1] ||&quot; in &quot;arg_default_logger&quot;. All of these methods are passed the values passed in from the arguments to the subclass, so you can either throw them away, honor them, die on usage, etc. To be clear, if you define your subclass, and someone uses it as follows:</p>

<pre>  use MyApp::Log::Contextual -default_logger =&gt; $foo,
                              -levels =&gt; [qw(bar baz biff)];
</pre>
<p>Your &quot;arg_default_logger&quot; method will get $foo and your &quot;arg_levels&quot; will get &quot;[qw(bar baz biff)]&quot;;</p>
<p>Additionally, the &quot;default_import&quot; method is what happens if a user tries to use your subclass with no arguments. The default just dies, but if you'd like to change the default to import a tag merely return the tags you'd like to import. So the following will all work:</p>

<pre>  sub default_import { ':log' }
  sub default_import { ':dlog' }
  sub default_import { qw(:dlog :log ) }
</pre>
<p>See Log::Contextual::Easy::Default for an example of a subclass of &quot;Log::Contextual&quot; that makes use of default import options.</p> <h2>FUNCTIONS</h2> <h3>set_logger</h3>
<pre>  my $logger = WarnLogger-&gt;new;
  set_logger $logger;
</pre>
<p>Arguments: &quot;LOGGER CODEREF&quot;</p>
<p>&quot;set_logger&quot; will just set the current logger to whatever you pass it. It expects a &quot;CodeRef&quot;, but if you pass it something else it will wrap it in a &quot;CodeRef&quot; for you. &quot;set_logger&quot; is really meant only to be called from a top-level script. To avoid foot-shooting the function will warn if you call it more than once.</p> <h3>with_logger</h3>
<pre>  my $logger = WarnLogger-&gt;new;
  with_logger $logger =&gt; sub {
    if (1 == 0) {
      log_fatal { 'Non Logical Universe Detected' };
    } else {
      log_info  { 'All is good' };
    }
  };
</pre>
<p>Arguments: &quot;LOGGER CODEREF&quot;, &quot;CodeRef $to_execute&quot;</p>
<p>&quot;with_logger&quot; sets the logger for the scope of the &quot;CodeRef&quot; $to_execute. As with &quot;set_logger&quot;, &quot;with_logger&quot; will wrap $returning_logger with a &quot;CodeRef&quot; if needed.</p> <h3>has_logger</h3>
<pre>  my $logger = WarnLogger-&gt;new;
  set_logger $logger unless has_logger;
</pre>
<p>Arguments: none</p>
<p>&quot;has_logger&quot; will return true if a logger has been set.</p> <h3>log_$level</h3>
<p>Import Tag: &quot;:log&quot;</p>
<p>Arguments: &quot;CodeRef $returning_message, @args&quot;</p>
<p>&quot;log_$level&quot; functions all work the same except that a different method is called on the underlying $logger object. The basic pattern is:</p>

<pre>  sub log_$level (&amp;@) {
    if ($logger-&gt;is_$level) {
      $logger-&gt;$level(shift-&gt;(@_));
    }
    @_
  }
</pre>
<p>Note that the function returns its arguments. This can be used in a number of ways, but often it's convenient just for partial inspection of passthrough data</p>

<pre>  my @friends = log_trace {
    'friends list being generated, data from first friend: ' .
      Dumper($_[0]-&gt;TO_JSON)
  } generate_friend_list();
</pre>
<p>If you want complete inspection of passthrough data, take a look at the &quot;Dlog_$level&quot; functions.</p>
<p>Which functions are exported depends on what was passed to &quot;-levels&quot;. The default (no &quot;-levels&quot; option passed) would export:</p>
<dl> 
<dt>log_trace</dt> 
 
<dt>log_debug</dt> 
 
<dt>log_info</dt> 
 
<dt>log_warn</dt> 
 
<dt>log_error</dt> 
 
<dt>log_fatal</dt> 
<dd><b>Note:</b> &quot;log_fatal&quot; does not call &quot;die&quot; for you, see &quot;EXCEPTIONS AND ERROR HANDLING&quot;</dd>
</dl> <h3>slog_$level</h3>
<p>Mostly the same as &quot;log_$level&quot;, but expects a string as first argument, not a block. Arguments are passed through just the same, but since it's just a string, interpolation of arguments into it must be done manually.</p>

<pre>  my @friends = slog_trace 'friends list being generated.', generate_friend_list();
</pre> <h3>logS_$level</h3>
<p>Import Tag: &quot;:log&quot;</p>
<p>Arguments: &quot;CodeRef $returning_message, Item $arg&quot;</p>
<p>This is really just a special case of the &quot;log_$level&quot; functions. It forces scalar context when that is what you need. Other than that it works exactly same:</p>

<pre>  my $friend = logS_trace {
    'I only have one friend: ' .  Dumper($_[0]-&gt;TO_JSON)
  } friend();
</pre>
<p>See also: &quot;DlogS_$level&quot;.</p> <h3>slogS_$level</h3>
<p>Mostly the same as &quot;logS_$level&quot;, but expects a string as first argument, not a block. Arguments are passed through just the same, but since it's just a string, interpolation of arguments into it must be done manually.</p>

<pre>  my $friend = slogS_trace 'I only have one friend.', friend();
</pre> <h3>Dlog_$level</h3>
<p>Import Tag: &quot;:dlog&quot;</p>
<p>Arguments: &quot;CodeRef $returning_message, @args&quot;</p>
<p>All of the following six functions work the same as their &quot;log_$level&quot; brethren, except they return what is passed into them and put the stringified (with Data::Dumper::Concise) version of their args into $_. This means you can do cool things like the following:</p>

<pre>  my @nicks = Dlog_debug { &quot;names: $_&quot; } map $_-&gt;value, $frew-&gt;names-&gt;all;
</pre>
<p>and the output might look something like:</p>

<pre>  names: &quot;fREW&quot;
  &quot;fRIOUX&quot;
  &quot;fROOH&quot;
  &quot;fRUE&quot;
  &quot;fiSMBoC&quot;
</pre>
<p>Which functions are exported depends on what was passed to &quot;-levels&quot;. The default (no &quot;-levels&quot; option passed) would export:</p>
<dl> 
<dt>Dlog_trace</dt> 
 
<dt>Dlog_debug</dt> 
 
<dt>Dlog_info</dt> 
 
<dt>Dlog_warn</dt> 
 
<dt>Dlog_error</dt> 
 
<dt>Dlog_fatal</dt> 
<dd><b>Note:</b> &quot;Dlog_fatal&quot; does not call &quot;die&quot; for you, see &quot;EXCEPTIONS AND ERROR HANDLING&quot;</dd>
</dl> <h3>Dslog_$level</h3>
<p>Mostly the same as &quot;Dlog_$level&quot;, but expects a string as first argument, not a block. Arguments are passed through just the same, but since it's just a string, no interpolation point can be used, instead the Dumper output is appended.</p>

<pre>  my @nicks = Dslog_debug &quot;names: &quot;, map $_-&gt;value, $frew-&gt;names-&gt;all;
</pre> <h3>DlogS_$level</h3>
<p>Import Tag: &quot;:dlog&quot;</p>
<p>Arguments: &quot;CodeRef $returning_message, Item $arg&quot;</p>
<p>Like &quot;logS_$level&quot;, these functions are a special case of &quot;Dlog_$level&quot;. They only take a single scalar after the $returning_message instead of slurping up (and also setting &quot;wantarray&quot;) all the @args</p>

<pre>  my $pals_rs = DlogS_debug { &quot;pals resultset: $_&quot; }
    $schema-&gt;resultset('Pals')-&gt;search({ perlers =&gt; 1 });
</pre> <h3>DslogS_$level</h3>
<p>Mostly the same as &quot;DlogS_$level&quot;, but expects a string as first argument, not a block. Arguments are passed through just the same, but since it's just a string, no interpolation point can be used, instead the Dumper output is appended.</p>

<pre>  my $pals_rs = DslogS_debug &quot;pals resultset: &quot;,
    $schema-&gt;resultset('Pals')-&gt;search({ perlers =&gt; 1 });
</pre> <h2>LOGGER CODEREF</h2>
<p>Anywhere a logger object can be passed, a coderef is accepted. This is so that the user can use different logger objects based on runtime information. The logger coderef is passed the package of the caller, and the caller level the coderef needs to use if it wants more caller information. The latter is in a hashref to allow for more options in the future.</p>
<p>Here is a basic example of a logger that exploits &quot;caller&quot; to reproduce the output of &quot;warn&quot; with a logger:</p>

<pre>  my @caller_info;
  my $var_log = Log::Contextual::SimpleLogger-&gt;new({
    levels  =&gt; [qw(trace debug info warn error fatal)],
    coderef =&gt; sub { chomp($_[0]); warn &quot;$_[0] at $caller_info[1] line $caller_info[2].\n&quot; }
  });
  my $warn_faker = sub {
    my ($package, $args) = @_;
    @caller_info = caller($args-&gt;{caller_level});
    $var_log
  };
  set_logger($warn_faker);
  log_debug { 'test' };
</pre>
<p>The following is an example that uses the information passed to the logger coderef. It sets the global logger to $l3, the logger for the &quot;A1&quot; package to $l1, except the &quot;lol&quot; method in &quot;A1&quot; which uses the $l2 logger and lastly the logger for the &quot;A2&quot; package to $l2.</p>
<p>Note that it increases the caller level as it dispatches based on where the caller of the log function, not the log function itself.</p>

<pre>  my $complex_dispatcher = do {
    my $l1 = ...;
    my $l2 = ...;
    my $l3 = ...;
    my %registry = (
      -logger =&gt; $l3,
      A1 =&gt; {
        -logger =&gt; $l1,
        lol     =&gt; $l2,
      },
      A2 =&gt; { -logger =&gt; $l2 },
    );
    sub {
      my ( $package, $info ) = @_;
      my $logger = $registry{'-logger'};
      if (my $r = $registry{$package}) {
        $logger = $r-&gt;{'-logger'} if $r-&gt;{'-logger'};
        my (undef, undef, undef, $sub) = caller($info-&gt;{caller_level} + 1);
        $sub =~ s/^\Q$package\E:://g;
        $logger = $r-&gt;{$sub} if $r-&gt;{$sub};
      }
      return $logger;
    }
  };
  set_logger $complex_dispatcher;
</pre> <h2>LOGGER INTERFACE</h2>
<p>Because this module is ultimately pretty looking glue (glittery?) with the awesome benefit of the Contextual part, users will often want to make their favorite logger work with it. The following are the methods that should be implemented in the logger:</p>

<pre>  is_trace
  is_debug
  is_info
  is_warn
  is_error
  is_fatal
  trace
  debug
  info
  warn
  error
  fatal
</pre>
<p>The first six merely need to return true if that level is enabled. The latter six take the results of whatever the user returned from their coderef and log them. For a basic example see Log::Contextual::SimpleLogger.</p> <h2>LOG ROUTING</h2>
<p>In between the loggers and the log functions is a log router that is responsible for finding a logger to handle the log event and passing the log information to the logger. This relationship is described in the documentation for &quot;Log::Contextual::Role::Router&quot;.</p>
<p>&quot;Log::Contextual&quot; and packages that extend it will by default share a router singleton that implements the <b>with_logger()</b> and <b>set_logger()</b> functions and also respects the -logger, -package_logger, and -default_logger import options with their associated default value functions. The router singleton is available as the return value of the <b>router()</b> function. Users of Log::Contextual may overload <b>router()</b> to return instances of custom log routers that could for example work with loggers that use a different interface.</p> <h2>EXCEPTIONS AND ERROR HANDLING</h2>
<p>&quot;Log::Contextual&quot;, by design, does not <b>intentionally</b> invoke &quot;die&quot; on your behalf(*see footnote*) for &quot;log_fatal&quot;.</p>
<p>Logging events are characterized as information, not flow control, and conflating the two results in negative design anti-patterns.</p>
<p>As such, &quot;log_fatal&quot; would at be better used to communicate information about a <i>future</i> failure, for example:</p>

<pre>  if ( condition ) {
    log_fatal { &quot;Bad Condition is true&quot; };
    die My::Exception-&gt;new();
  }
</pre>
<p>This has a number of benefits:</p>
<ul> <li>You're more likely to want to use useful Exception Objects and flow control instead of cheating with log messages.</li> <li>You're less likely to run a risk of losing what the actual problem was when some error occurs in your creation of the Exception Object</li> <li>You're less likely to run the risk of losing important log context due to exceptions occurring mid way through &quot;die&quot; unwinding and &quot;exit&quot; global destruction.</li>
</ul>
<p>If you're still too lazy to use exceptions, then you can do what you probably want as follows:</p>

<pre>  if ( ... ) {
    log_fatal { &quot;Bad condition is true&quot; };
    die &quot;Bad condtion is true&quot;;
  }
</pre>
<p>Or for &quot;:dlog&quot; style:</p>

<pre>  use Data::Dumper::Consise qw( Dumper );
  if ( ... ) {
    # Dlog_fatal but not
    my $reason = &quot;Bad condtion is true because: &quot; . Dumper($thing);
    log_fatal { $reason };
    die $reason;
  }
</pre> <h3>footnote</h3>
<p>The underlying behaviour of &quot;log_fatal&quot; is dependent on the backing library.</p>
<p>All the Loggers shipping with &quot;Log::Contextual&quot; behave this way, as do many of the supported loggers, like &quot;Log::Log4perl&quot;. However, not all loggers work this way, and one must be careful.</p>
<p>&quot;Log::Dispatch&quot; doesn't support implementing &quot;log_fatal&quot; at all</p>
<p>&quot;Log::Dispatchouli&quot; implements &quot;log_fatal&quot; using &quot;die&quot; ( via Carp )</p> <h2>DESIGNER</h2>
<p>mst - Matt S. Trout &lt;mst@shadowcat.co.uk&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/haarg/Log-Contextual/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Christian Walde &lt;walde.christian@gmail.com&gt;</li> <li>Dan Book &lt;grinnz@grinnz.com&gt;</li> <li>Florian Schlichtin &lt;fsfs@debian.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Jakob Voss &lt;voss@gbv.de&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Matt S Trout &lt;mst@shadowcat.co.uk&gt;</li> <li>Peter Rabbitson &lt;ribasushi@cpan.org&gt;</li> <li>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</li> <li>Tyler Riddle &lt;t.riddle@shadowcat.co.uk&gt;</li> <li>Wes Malone &lt;wes@mitsi.com&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
