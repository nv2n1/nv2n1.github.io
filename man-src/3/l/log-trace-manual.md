---
title: "Log::Trace::Manual(3)"
name: "log-trace-manual"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-trace-manual/"
description: "Log::Trace::Manual – A guide to using Log::Trace"
---

<p>Log::Trace::Manual – A guide to using Log::Trace</p> <h2>DESCRIPTION</h2>
<p>This is a brief guide to how you can use the Log::Trace module in your scripts and modules. The &quot;Log::Trace&quot; documentation has a comprehensive list of options.</p> <h2>The basics</h2>
<p>You can enable tracing by specifying the tracing target via the '&quot;use&quot;' statement or at runtime via the &quot;import()&quot; method. In most cases, you'll want to keep the code that enables tracing in a single point, usually the main script of your application. In general, modules should avoid directly setting tracing options.</p> <h3>using Log::Trace in your scripts</h3>
<p>Here's a slightly contrived example which demonstrates the &quot;TRACE&quot;, &quot;TRACEF&quot;, &quot;DUMP&quot; and &quot;TRACE_HERE&quot; functions:</p>

<pre>        #!/usr/bin/perl -w
        use strict;
        use Another::Module;
        use Log::Trace log =&gt; '/var/log/myapp.log';
        TRACE(&quot;-------- Starting archiver ---------&quot;);
        TRACEF(&quot;We are going to try to archive %d items&quot;, scalar @ARGV);
        DUMP(&quot;List of things to archive&quot;, \@ARGV);
        archive_em($_) foreach(@ARGV);
        sub archive_em {
                TRACE_HERE();
                my $thing = shift;
                unless (Another::Module::check_safe($thing)) {
                        warn &quot;bad chars in: $thing&quot;;
                        return;
                }
                rename $thing, $thing.&quot;.archive&quot; or warn &quot;Couldn't archive $thing: $!&quot;;
                TRACE(&quot;Tried to archive $thing&quot;);
        }
</pre>
<p>Note the way &quot;Log::Trace&quot; is imported. The import list controls where the output of the four tracing functions goes. Instead we could have done:</p>

<pre>        use Log::Trace qw(warn);
</pre>
<p>and the trace output would have gone to STDERR.</p> <h3>Using Log::Trace with modules</h3>
<p>In the previous example, tracing was enabled only in the main script. Now we'll see how to enable tracing in &quot;Another::Module&quot; at the same time.</p>
<p>First, &quot;Another::Module&quot; needs to define a &quot;TRACE&quot; subroutine. It may also define &quot;TRACEF&quot;, &quot;TRACE_HERE&quot; and &quot;DUMP&quot; stubs. It can do that simply by using &quot;Log::Trace&quot;. However, if &quot;Another::Module&quot; defines its own stub tracing functions, we can remove the dependency on &quot;Log::Trace&quot;.</p>

<pre>        package Another::Module;
        sub check_safe {my_routine {
                my $filename = shift;
                TRACE(&quot;Checking that '$filename' has safe characters&quot;);
                return $filename =~ /^([\w.\-/]+)$/
        }
        sub my_other_routine {
                TRACE_HERE();
        }
        # tracing stubs
        sub TRACE {}
        sub TRACE_HERE {}
</pre>
<p>Now, in the main script, we can change the '&quot;use&quot;' statement so tracing will be enabled in &quot;Another::Module&quot;:</p>

<pre>        use Log::Trace log =&gt; '/var/log/myapp.log', {Deep =&gt; 1};
</pre>
<p>By default, the &quot;Deep&quot; option will force &quot;Log::Trace&quot; to export tracing functions to any modules that define a &quot;TRACE&quot; subroutine. That includes modules that are not directly used by the main script. But this behaviour can be relaxed or tightened with other options. See &quot;Deep import&quot; for examples.</p>
<p>Adding &quot;TRACE&quot; and other stub functions to your module is an <i>Interface Contract</i> between your module and Log::Trace (in some software circles this might be given a name such as ISupportsTracing). Of course you can write other code that takes advantage of this interface completely independent of Log::Trace, e.g.</p>

<pre>        use Another::Module;
        if($ENV{DEBUG}) {
                *Another::Module::TRACE = sub {print &quot;TRACE: &quot;.join(&quot;\t&quot;,@_).&quot;\n&quot;};
        }
</pre> <h3>Error handling</h3>
<p>Since &quot;Log::Trace&quot; is designed with debugging in mind, all tracing failures are non-fatal, so allowing normal execution to continue. However, Log::Trace will report to STDERR that a problem has occurred.</p>
<p>For example, this code:</p>

<pre>        use Log::Trace file =&gt; '/myapp.log';
        TRACE('Running');
        print &quot;Hello World!\n&quot;;
</pre>
<p>Will produce this output:</p>

<pre>        Log::Trace: Cannot open /myapp.log : Permission denied at lib/Log/Trace.pm line &lt;nnn&gt;.
        Hello World!
</pre> <h2>Cookbook</h2> <h3>Enabling tracing on the command line</h3>
<p>You can invoke tracing on the command line:</p>

<pre>        perl -MLog::Trace=print -e &quot;TRACE('hello')&quot;
        perl -MLog::Trace=warn -e &quot;TRACE('hello')&quot;
        perl -MLog::Trace=log,test.log -e &quot;TRACE('hello')&quot;
</pre>
<p>However you can't apply this approach to scripts that use &quot;Log::Trace&quot; or define a &quot;TRACE&quot; stub as these will clobber *main::TRACE set up by -M when they are compiled. Fortunately it is straightforward to write your command-line scripts so you can, for example, get trace output with -t and deep trace output with -T:</p>

<pre>        use Log::Trace;
        use Getopt::Std;
        use MyModule;
        use vars qw($opt_t $opt_T);
        getopts(&quot;tT&quot;);
        # tracing
        import Log::Trace 'print' if $opt_t;
        import Log::Trace 'print' =&gt; {Deep =&gt; 1} if $opt_T;
        do_something_involving_tracing();
</pre> <h3>Sending TRACE output to browser in CGI</h3>
<p>Whilst tracing to a log file or &quot;STDERR&quot; is tolerable for CGIs, it's often far more convenient to return the tracing information back to the browser of the client-side developer.</p>

<pre>        use CGI;
        use constant DEV_SERVER =&gt; 1;
        my $trace_buffer;
        if(DEV_SERVER &amp;&amp; CGI::param('Tracing')) {
                require Log::Trace;
                import Log::Trace buffer =&gt; \$trace_buffer, {Deep =&gt; 1};
        }
        my $output = do_everything();
        print CGI::header();
        print $output;
        if (DEV_SERVER &amp;&amp; $trace_buffer)
        {
                print &quot;\n\n&quot;, &quot;&lt;pre&gt;&quot;, CGI::escapeHTML($trace_buffer), &quot;&lt;/pre&gt;&quot;;
        }
</pre>
<p>You should remember to change the &quot;DEV_SERVER&quot; constant when releasing the CGI to a production environment.</p> <h3>Log levels</h3>
<p>&quot;Log::Trace&quot; can filter the tracing output by referring to the logging level. The logging level is defined when you enable tracing. &quot;Log::Trace&quot; doesn't impose any conventions on the levels. The default levels implementation requires that the levels be numeric, but that can be overriden.</p>
<p>In the simplest case, you can specify the level as a threshold value:</p>

<pre>        use Log::Trace print =&gt; {Level =&gt; 3};
</pre>
<p>In this example, all trace messages at level 3 or below will be output.</p>
<p>You can also specify a list of valid levels:</p>

<pre>        use Log::Trace print =&gt; {Level =&gt; [0 .. 3, 7]};
</pre>
<p>All the tracing functions accept a hash as an optional first parameter where you can specify the level for that trace message. E.g.:</p>

<pre>        TRACE({Level =&gt; 4}, &quot;This is a warning&quot;);
        TRACEF({Level =&gt; 6}, &quot;%d items found&quot;, scalar @items);
        TRACE_HERE({Level =&gt; 10});
        DUMP({Level =&gt; 8}, 'Retrieved data', \%data);
</pre>
<p>&quot;DUMP&quot; is designed to accept a hash as its first parameter, but there may be cases where you wish to dump a hash that contains a &quot;Level&quot; key. In those cases, you can take advantage of the return value of &quot;DUMP()&quot;:</p>

<pre>        my $dumped = DUMP({Level =&gt; 1, Health =&gt; '0.68'});
        TRACE({Level =&gt; 8}, 'Game stats', $dumped);
</pre>
<p>If you specify a tracing level when you enable &quot;Log::Trace&quot;, then tracing messages that do not specify a level will not be output, unless you include &quot;undef&quot; in the trace levels:</p>

<pre>        use Log::Trace print =&gt; {Level =&gt; [3, undef]};
        TRACE(&quot;This is level undef, and will be output&quot;);
        TRACE({Level =&gt; 3}, &quot;This will also be output&quot;);
        TRACE({Level =&gt; 8}, &quot;... but this won't&quot;);
</pre>
<p>Here are some sample tracing levels (borrowed from Log::Agent) which you can use as a guide:</p>

<pre>        0       emergency
        1       alert
        2       critical
        3       error
        4       warning
        6       notice
        8       info
        10      debug
</pre> <h3>Fine-tuning deep import</h3>
<p>Occasionally you won't want to see the trace output from ALL your modules in your application. For example your application may give a module a huge data structure or call it in a long loop. The &quot;Exclude&quot; option allows you to mask out one or more modules.</p>

<pre>        use Log::Trace warn =&gt; {'Deep' =&gt; 1, 'Exclude' =&gt; 'MyVerboseModule'};
</pre>
<p>or</p>

<pre>        use Log::Trace warn =&gt; {'Deep' =&gt; 1, 'Exclude' =&gt; ['MyVerboseModule', 'Another::Module']};
</pre>
<p>Conversely you can use an opt-in approach rather than opt-out. The &quot;Match&quot; option allows a regular expression to be used to select which packages are initialised by Log::Trace. For example:</p>

<pre>        use Log::Trace print =&gt; {'Deep' =&gt; 1, 'Match' =&gt; qr/^MySubSystem::/};
</pre> <h2>Advanced features</h2> <h3>Issues with the order of importing</h3>
<p>When the Deep or Everywhere options are used, Log::Trace is imported into all the packages which have been compiled so far.</p>

<pre>        use Package::Foo;
        use Log::Trace ('print' =&gt; {Deep =&gt; 1});
        use Package::Bar; #Compiled after Log::Trace is imported
</pre>
<p>In this example, the TRACE function in Package::Bar won't be overridden. It's trivial to swap the order in the example above so that Log::Trace is the last module used, but suppose you have a module (such as a factory) that loads others on demand:</p>

<pre>        package MyApp::Reader;
        sub new {
                my $package = shift;
                my $type = shift;
                die unless($type =~ /^MyApp::Reader::\w+$/);
                eval &quot;require $type&quot;;
                die($@) if($@);
                return $type-&gt;new(@_);
        }
</pre>
<p>How do you ensure Log::Trace gets imported into the backend MyApp::Reader::* modules (without polluting all your modules with Log::Trace::import calls)?</p>
<dl> 
<dt>Using the (experimental) AutoImport feature</dt> 
<dd>The AutoImport feature will override &quot;CORE::require&quot; so that from now on any modules that are loaded will have the Log::Trace import run against them:  <pre>        use Log::Trace('log' =&gt; '/var/log/myapp.log', {'Deep' =&gt; 1, 'AutoImport' =&gt; 1});
    </pre> <p>This only works with recent versions of perl (see the ENVIRONMENT NOTES in Log::Trace).</p> </dd> 
<dt>Getting the factory to wire the components it produces</dt> 
<dd>A more &quot;low-tech&quot; approach that works with all versions of perl is to get the factory to attach the stub functions of the modules it loads to whatever its own stub functions have been wired to by the caller.  <pre>        package MyApp::Reader;
        sub new {
                my $package = shift;
                my $type = shift;
                die unless($type =~ /^MyApp::Reader::\w+$/);
                eval &quot;require $type&quot;;
                die($@) if($@);
                # Wire the component we've created into whatever
                # our TRACE etc function has been wired to
                *{&quot;$type\::TRACE&quot;} = \&amp;MyApp::Reader::TRACE;
                *{&quot;$type\::DUMP&quot;} = \&amp;MyApp::Reader::DUMP;
                return $type-&gt;new(@_);
        }
    </pre> </dd>
</dl> <h3>Custom TRACE functions</h3>
<p>If &quot;STDOUT&quot;, &quot;STDERR&quot;, &quot;syslog&quot;, a file, a file handle, or a buffer is not to your liking then the custom method is for you.</p>
<p>Suppose you want to send your Log::Trace output into a database:</p>

<pre>        our $sth;
        $sth = setup_logging_statement();
        use Log::Trace custom =&gt; \&amp;log_to_database;
        sub log_to_database {
                #TRACE can get any number of arguments
                my $message = join(&quot;,&quot;, @_);
                $sth-&gt;execute($message);
        }
</pre> <h3>Controlling DUMP output</h3>
<p>By default, Data::Dumper is used with a fixed set of options for DUMP output. You can choose a different serialiser using the &quot;Dumper&quot; option:</p>

<pre>        import Log::Trace('print' =&gt; {Dumper =&gt; &quot;YAML&quot;}});
</pre>
<p>Where the string refers to a Data::Serializer::* backend. You can also control the options passed to the Data::Serializer backend (and thus customise the DUMP output) by passing a hashref of Data::Serializer contructor options:</p>

<pre>        import Log::Trace('print' =&gt; {Dumper =&gt; {
                serializer =&gt; 'XML::Dumper',
                options =&gt; {
                        dtd =&gt; 'path/to/my.dtd'                 
                }
        }});
</pre>
<p>At the time of writing, not all the configuration options of the underlying serialisation modules are exposed via their Data::Serializer wrappers. If you find this a limitation, please contribute patches to extend these modules as this will benefit a number of other modules that make use of the Data::Serializer API.</p> <h3>Execution path vs. profiling</h3>
<p>You can use the &quot;AllSubs&quot; tracing option to trace the execution path through each subroutine. By default &quot;Log::Trace&quot; only wraps each subroutine in packages with &quot;TRACE&quot; defined. You can force it to do it to all modules using the &quot;Everywhere&quot; option. The following:</p>

<pre>        use Data::Dumper;
        use Log::Trace print =&gt; {AllSubs =&gt; 1, Verbose =&gt; 1, Everywhere =&gt; 1, Exclude =&gt; 'Config'};
        Data::Dumper-&gt;Dumpperl([[4]]);
</pre>
<p>generates the output:</p>

<pre>        main::__ANON__ (3) :: Data::Dumper::Dumpperl(  )
        Data::Dumper::Dumpperl (3) :: Data::Dumper::new(  )
        Data::Dumper::Dumpperl (3) :: Data::Dumper::_dump( Data::Dumper, ... )
        Data::Dumper::_dump (205) :: overload::StrVal( ARRAY, ... )
        overload::StrVal (239) :: overload::OverloadedStringify( ARRAY, ... )
        overload::OverloadedStringify (92) :: overload::mycan(  )
        overload::OverloadedStringify (92) :: overload::ov_method(      )
        overload::OverloadedStringify (92) :: overload::mycan(  )
        overload::OverloadedStringify (92) :: overload::ov_method(      )
        overload::OverloadedStringify (92) :: overload::mycan(  )
        overload::OverloadedStringify (92) :: overload::ov_method(      )
        overload::OverloadedStringify (92) :: overload::mycan(  )
        overload::OverloadedStringify (92) :: overload::ov_method(      )
        Data::Dumper::_dump (205) :: Data::Dumper::_dump( Data::Dumper, ... )
        (eval) (0) :: Data::Dumper::DESTROY( Data::Dumper, ... )
</pre> <h3>Targeting one module</h3>
<p>You may wonder &quot;How do I trace what's going on in module Acme::Foo I downloaded from CPAN that isn't Log::Trace enabled?&quot;. Assuming the module doesn't have any other kind of tracing that you can hook into, all you can do is use the &quot;AllSubs&quot; approach. Assuming that's OK, you can restrict this to just the offending module with:</p>

<pre>        use Log::Trace print =&gt; {AllSubs =&gt; 1, Everywhere =&gt; 1, Match =&gt; qr/^Acme:Foo$/};
</pre> <h3>Avoiding performance penalty</h3>
<p>Although the trace stubs don't do anything, they do incur a small function call overhead. If this performance hit is unacceptable, you can use a constant to enable/disable all the &quot;Log::Trace&quot; statements in your code. The test for the constant value will be optimised out at compile time so no runtime overhead is incurred if the constant has a false value:</p>

<pre>        package ThrashMe;
        use constant TRACING_ENABLED =&gt; 1; #Set to zero to optimise
        sub performance_critical {
                TRACE(&quot;this may slow things down&quot;) if(TRACING_ENABLED);
                do_stuff();
        }
        sub TRACE{}
        1;
</pre> <h2>REVISION</h2>
<p>$Revision: 1.9 $</p>
