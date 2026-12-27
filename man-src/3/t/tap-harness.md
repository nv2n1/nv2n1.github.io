---
title: "TAP::Harness(3)"
name: "tap-harness"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-harness/"
description: "TAP::Harness – Run test scripts with statistics"
---

<p>TAP::Harness – Run test scripts with statistics</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>This is a simple test harness which allows tests to be run and results automatically aggregated and output to STDOUT.</p> <h2>SYNOPSIS</h2>
<pre><code> use TAP::Harness;
 my $harness = TAP::Harness-&gt;new( \%args );
 $harness-&gt;runtests(@tests);</code></pre><h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre> my %args = (
    verbosity =&gt; 1,
    lib     =&gt; [ 'lib', 'blib/lib', 'blib/arch' ],
 )
 my $harness = TAP::Harness-&gt;new( \%args );
</pre>
<p>The constructor returns a new &quot;TAP::Harness&quot; object. It accepts an optional hashref whose allowed keys are:</p>
<ul> <li>&quot;verbosity&quot; <p>Set the verbosity level:</p>  <pre>     1   verbose        Print individual test results to STDOUT.
     0   normal
    -1   quiet          Suppress some test output (mostly failures 
                        while tests are running).
    -2   really quiet   Suppress everything but the tests summary.
    -3   silent         Suppress everything.
    </pre> </li> <li>&quot;timer&quot; <p>Append run time for each test to output. Uses Time::HiRes if available.</p> </li> <li>&quot;failures&quot; <p>Show test failures (this is a no-op if &quot;verbose&quot; is selected).</p> </li> <li>&quot;comments&quot; <p>Show test comments (this is a no-op if &quot;verbose&quot; is selected).</p> </li> <li>&quot;show_count&quot; <p>Update the running test count during testing.</p> </li> <li>&quot;normalize&quot; <p>Set to a true value to normalize the TAP that is emitted in verbose modes.</p> </li> <li>&quot;lib&quot; <p>Accepts a scalar value or array ref of scalar values indicating which paths to allowed libraries should be included if Perl tests are executed. Naturally, this only makes sense in the context of tests written in Perl.</p> </li> <li>&quot;switches&quot; <p>Accepts a scalar value or array ref of scalar values indicating which switches should be included if Perl tests are executed. Naturally, this only makes sense in the context of tests written in Perl.</p> </li> <li>&quot;test_args&quot; <p>A reference to an @INC style array of arguments to be passed to each test program.</p>  <pre>  test_args =&gt; ['foo', 'bar'],
    </pre> <p>if you want to pass different arguments to each test then you should pass a hash of arrays, keyed by the alias for each test:</p>  <pre>  test_args =&gt; {
    my_test    =&gt; ['foo', 'bar'],
    other_test =&gt; ['baz'],
  }
    </pre> </li> <li>&quot;color&quot; <p>Attempt to produce color output.</p> </li> <li>&quot;exec&quot; <p>Typically, Perl tests are run through this. However, anything which spits out TAP is fine. You can use this argument to specify the name of the program (and optional switches) to run your tests with:</p>  <pre>  exec =&gt; ['/usr/bin/ruby', '-w']
    </pre> <p>You can also pass a subroutine reference in order to determine and return the proper program to run based on a given test script. The subroutine reference should expect the TAP::Harness object itself as the first argument, and the file name as the second argument. It should return an array reference containing the command to be run and including the test file name. It can also simply return &quot;undef&quot;, in which case TAP::Harness will fall back on executing the test script in Perl:</p>  <pre>    exec =&gt; sub {
        my ( $harness, $test_file ) = @_;
        # Let Perl tests run.
        return undef if $test_file =~ /[.]t$/;
        return [ qw( /usr/bin/ruby -w ), $test_file ]
          if $test_file =~ /[.]rb$/;
      }
    </pre> <p>If the subroutine returns a scalar with a newline or a filehandle, it will be interpreted as raw TAP or as a TAP stream, respectively.</p> </li> <li>&quot;merge&quot; <p>If &quot;merge&quot; is true the harness will create parsers that merge STDOUT and STDERR together for any processes they start.</p> </li> <li>&quot;sources&quot; <p><i>NEW to 3.18</i>.</p> <p>If set, &quot;sources&quot; must be a hashref containing the names of the TAP::Parser::SourceHandlers to load and/or configure. The values are a hash of configuration that will be accessible to the source handlers via &quot;config_for&quot; in TAP::Parser::Source.</p> <p>For example:</p>  <pre>  sources =&gt; {
    Perl =&gt; { exec =&gt; '/path/to/custom/perl' },
    File =&gt; { extensions =&gt; [ '.tap', '.txt' ] },
    MyCustom =&gt; { some =&gt; 'config' },
  }
    </pre> <p>The &quot;sources&quot; parameter affects how &quot;source&quot;, &quot;tap&quot; and &quot;exec&quot; parameters are handled.</p> <p>For more details, see the &quot;sources&quot; parameter in &quot;new&quot; in TAP::Parser, TAP::Parser::Source, and TAP::Parser::IteratorFactory.</p> </li> <li>&quot;aggregator_class&quot; <p>The name of the class to use to aggregate test results. The default is TAP::Parser::Aggregator.</p> </li> <li>&quot;version&quot; <p><i>NEW to 3.22</i>.</p> <p>Assume this TAP version for TAP::Parser instead of default TAP version 12.</p> </li> <li>&quot;formatter_class&quot; <p>The name of the class to use to format output. The default is TAP::Formatter::Console, or TAP::Formatter::File if the output isn't a TTY.</p> </li> <li>&quot;multiplexer_class&quot; <p>The name of the class to use to multiplex tests during parallel testing. The default is TAP::Parser::Multiplexer.</p> </li> <li>&quot;parser_class&quot; <p>The name of the class to use to parse TAP. The default is TAP::Parser.</p> </li> <li>&quot;scheduler_class&quot; <p>The name of the class to use to schedule test execution. The default is TAP::Parser::Scheduler.</p> </li> <li>&quot;formatter&quot; <p>If set &quot;formatter&quot; must be an object that is capable of formatting the TAP output. See TAP::Formatter::Console for an example.</p> </li> <li>&quot;errors&quot; <p>If parse errors are found in the TAP output, a note of this will be made in the summary report. To see all of the parse errors, set this argument to true:</p>  <pre>  errors =&gt; 1
    </pre> </li> <li>&quot;directives&quot; <p>If set to a true value, only test results with directives will be displayed. This overrides other settings such as &quot;verbose&quot; or &quot;failures&quot;.</p> </li> <li>&quot;ignore_exit&quot; <p>If set to a true value instruct &quot;TAP::Parser&quot; to ignore exit and wait status from test scripts.</p> </li> <li>&quot;jobs&quot; <p>The maximum number of parallel tests to run at any time. Which tests can be run in parallel is controlled by &quot;rules&quot;. The default is to run only one test at a time.</p> </li> <li>&quot;rules&quot; <p>A reference to a hash of rules that control which tests may be executed in parallel. If no rules are declared and CPAN::Meta::YAML is available, &quot;TAP::Harness&quot; attempts to load rules from a YAML file specified by the &quot;rulesfile&quot; parameter. If no rules file exists, the default is for all tests to be eligible to be run in parallel.</p> <p>Here some simple examples. For the full details of the data structure and the related glob-style pattern matching, see &quot;Rules data structure&quot; in TAP::Parser::Scheduler.</p>  <pre>    # Run all tests in sequence, except those starting with &quot;p&quot;
    $harness-&gt;rules({
        par =&gt; 't/p*.t'
    });
    # Equivalent YAML file
    ---
    par: t/p*.t
    # Run all tests in parallel, except those starting with &quot;p&quot;
    $harness-&gt;rules({
        seq =&gt; [
                  { seq =&gt; 't/p*.t' },
                  { par =&gt; '**'     },
               ],
    });
    # Equivalent YAML file
    ---
    seq:
        - seq: t/p*.t
        - par: **
    # Run some  startup tests in sequence, then some parallel tests than some
    # teardown tests in sequence.
    $harness-&gt;rules({
        seq =&gt; [
            { seq =&gt; 't/startup/*.t' },
            { par =&gt; ['t/a/*.t','t/b/*.t','t/c/*.t'], }
            { seq =&gt; 't/shutdown/*.t' },
        ],
    });
    # Equivalent YAML file
    ---
    seq:
        - seq: t/startup/*.t
        - par:
            - t/a/*.t
            - t/b/*.t
            - t/c/*.t
        - seq: t/shutdown/*.t
    </pre> <p>This is an experimental feature and the interface may change.</p> </li> <li>&quot;rulesfiles&quot; <p>This specifies where to find a YAML file of test scheduling rules. If not provided, it looks for a default file to use. It first checks for a file given in the &quot;HARNESS_RULESFILE&quot; environment variable, then it checks for <i>testrules.yml</i> and then <i>t/testrules.yml</i>.</p> </li> <li>&quot;stdout&quot; <p>A filehandle for catching standard output.</p> </li> <li>&quot;trap&quot; <p>Attempt to print summary information if run is interrupted by SIGINT (Ctrl-C).</p> </li>
</ul>
<p>Any keys for which the value is &quot;undef&quot; will be ignored.</p> <h3>Instance Methods</h3>
<p><i>&quot;runtests&quot;</i><i></i></p>

<pre>    $harness-&gt;runtests(@tests);
</pre>
<p>Accepts an array of @tests to be run. This should generally be the names of test files, but this is not required. Each element in @tests will be passed to TAP::Parser::new() as a &quot;source&quot;. See TAP::Parser for more information.</p>
<p>It is possible to provide aliases that will be displayed in place of the test name by supplying the test as a reference to an array containing &quot;[ $test, $alias ]&quot;:</p>

<pre>    $harness-&gt;runtests( [ 't/foo.t', 'Foo Once' ],
                        [ 't/foo.t', 'Foo Twice' ] );
</pre>
<p>Normally it is an error to attempt to run the same test twice. Aliases allow you to overcome this limitation by giving each run of the test a unique name.</p>
<p>Tests will be run in the order found.</p>
<p>If the environment variable &quot;PERL_TEST_HARNESS_DUMP_TAP&quot; is defined it should name a directory into which a copy of the raw TAP for each test will be written. TAP is written to files named for each test. Subdirectories will be created as needed.</p>
<p>Returns a TAP::Parser::Aggregator containing the test results.</p>
<p><i>&quot;summary&quot;</i><i></i></p>

<pre>  $harness-&gt;summary( $aggregator );
</pre>
<p>Output the summary for a TAP::Parser::Aggregator.</p>
<p><i>&quot;aggregate_tests&quot;</i><i></i></p>

<pre>  $harness-&gt;aggregate_tests( $aggregate, @tests );
</pre>
<p>Run the named tests and display a summary of result. Tests will be run in the order found.</p>
<p>Test results will be added to the supplied TAP::Parser::Aggregator. &quot;aggregate_tests&quot; may be called multiple times to run several sets of tests. Multiple &quot;Test::Harness&quot; instances may be used to pass results to a single aggregator so that different parts of a complex test suite may be run using different &quot;TAP::Harness&quot; settings. This is useful, for example, in the case where some tests should run in parallel but others are unsuitable for parallel execution.</p>

<pre>    my $formatter   = TAP::Formatter::Console-&gt;new;
    my $ser_harness = TAP::Harness-&gt;new( { formatter =&gt; $formatter } );
    my $par_harness = TAP::Harness-&gt;new(
        {   formatter =&gt; $formatter,
            jobs      =&gt; 9
        }
    );
    my $aggregator = TAP::Parser::Aggregator-&gt;new;
    $aggregator-&gt;start();
    $ser_harness-&gt;aggregate_tests( $aggregator, @ser_tests );
    $par_harness-&gt;aggregate_tests( $aggregator, @par_tests );
    $aggregator-&gt;stop();
    $formatter-&gt;summary($aggregator);
</pre>
<p>Note that for simpler testing requirements it will often be possible to replace the above code with a single call to &quot;runtests&quot;.</p>
<p>Each element of the @tests array is either:</p>
<ul> <li>the source name of a test to run</li> <li>a reference to a [ source name, display name ] array</li>
</ul>
<p>In the case of a perl test suite, typically <i>source names</i> are simply the file names of the test scripts to run.</p>
<p>When you supply a separate display name it becomes possible to run a test more than once; the display name is effectively the alias by which the test is known inside the harness. The harness doesn't care if it runs the same test more than once when each invocation uses a different name.</p>
<p><i>&quot;make_scheduler&quot;</i><i></i></p>
<p>Called by the harness when it needs to create a TAP::Parser::Scheduler. Override in a subclass to provide an alternative scheduler. &quot;make_scheduler&quot; is passed the list of tests that was passed to &quot;aggregate_tests&quot;.</p>
<p><i>&quot;jobs&quot;</i><i></i></p>
<p>Gets or sets the number of concurrent test runs the harness is handling. By default, this value is 1 -- for parallel testing, this should be set higher.</p>
<p><i>&quot;make_parser&quot;</i><i></i></p>
<p>Make a new parser and display formatter session. Typically used and/or overridden in subclasses.</p>

<pre>    my ( $parser, $session ) = $harness-&gt;make_parser;
</pre>
<p><i>&quot;finish_parser&quot;</i><i></i></p>
<p>Terminate use of a parser. Typically used and/or overridden in subclasses. The parser isn't destroyed as a result of this.</p> <h2>CONFIGURING</h2>
<p>&quot;TAP::Harness&quot; is designed to be easy to configure.</p> <h3>Plugins</h3>
<p>&quot;TAP::Parser&quot; plugins let you change the way TAP is <i>input</i> to and <i>output</i> from the parser.</p>
<p>TAP::Parser::SourceHandlers handle TAP <i>input</i>. You can configure them and load custom handlers using the &quot;sources&quot; parameter to &quot;new&quot;.</p>
<p>TAP::Formatters handle TAP <i>output</i>. You can load custom formatters by using the &quot;formatter_class&quot; parameter to &quot;new&quot;. To configure a formatter, you currently need to instantiate it outside of TAP::Harness and pass it in with the &quot;formatter&quot; parameter to &quot;new&quot;. This <i>may</i> be addressed by adding a <i>formatters</i> parameter to &quot;new&quot; in the future.</p> <h3>&quot;Module::Build&quot;</h3>
<p>Module::Build version 0.30 supports &quot;TAP::Harness&quot;.</p>
<p>To load &quot;TAP::Harness&quot; plugins, you'll need to use the &quot;tap_harness_args&quot; parameter to &quot;new&quot;, typically from your &quot;Build.PL&quot;. For example:</p>

<pre>  Module::Build-&gt;new(
      module_name        =&gt; 'MyApp',
      test_file_exts     =&gt; [qw(.t .tap .txt)],
      use_tap_harness    =&gt; 1,
      tap_harness_args   =&gt; {
          sources =&gt; {
              MyCustom =&gt; {},
              File =&gt; {
                  extensions =&gt; ['.tap', '.txt'],
              },
          },
          formatter_class =&gt; 'TAP::Formatter::HTML',
      },
      build_requires     =&gt; {
          'Module::Build' =&gt; '0.30',
          'TAP::Harness'  =&gt; '3.18',
      },
  )-&gt;create_build_script;
</pre>
<p>See &quot;new&quot;</p> <h3>&quot;ExtUtils::MakeMaker&quot;</h3>
<p>ExtUtils::MakeMaker does not support TAP::Harness out-of-the-box.</p> <h3>&quot;prove&quot;</h3>
<p>prove supports &quot;TAP::Harness&quot; plugins, and has a plugin system of its own. See &quot;FORMATTERS&quot; in prove, &quot;SOURCE HANDLERS&quot; in prove and App::Prove for more details.</p> <h2>WRITING PLUGINS</h2>
<p>If you can't configure &quot;TAP::Harness&quot; to do what you want, and you can't find an existing plugin, consider writing one.</p>
<p>The two primary use cases supported by TAP::Harness for plugins are <i>input</i> and <i>output</i>:</p>
<dl> 
<dt>Customize how TAP gets into the parser</dt> 
<dd>To do this, you can either extend an existing TAP::Parser::SourceHandler, or write your own. It's a pretty simple API, and they can be loaded and configured using the &quot;sources&quot; parameter to &quot;new&quot;.</dd> 
<dt>Customize how TAP results are output from the parser</dt> 
<dd>To do this, you can either extend an existing TAP::Formatter, or write your own. Writing formatters are a bit more involved than writing a <i>SourceHandler</i>, as you'll need to understand the TAP::Parser API. A good place to start is by understanding how &quot;aggregate_tests&quot; works. <p>Custom formatters can be loaded configured using the &quot;formatter_class&quot; parameter to &quot;new&quot;.</p> </dd>
</dl> <h2>SUBCLASSING</h2>
<p>If you can't configure &quot;TAP::Harness&quot; to do exactly what you want, and writing a plugin isn't an option, consider extending it. It is designed to be (mostly) easy to subclass, though the cases when sub-classing is necessary should be few and far between.</p> <h3>Methods</h3>
<p>The following methods are ones you may wish to override if you want to subclass &quot;TAP::Harness&quot;.</p>
<dl> 
<dt>&quot;new&quot;</dt> 
 
<dt>&quot;runtests&quot;</dt> 
 
<dt>&quot;summary&quot;</dt> 

</dl> <h2>REPLACING</h2>
<p>If you like the &quot;prove&quot; utility and TAP::Parser but you want your own harness, all you need to do is write one and provide &quot;new&quot; and &quot;runtests&quot; methods. Then you can use the &quot;prove&quot; utility like so:</p>

<pre> prove --harness My::Test::Harness
</pre>
<p>Note that while &quot;prove&quot; accepts a list of tests (or things to be tested), &quot;new&quot; has a fairly rich set of arguments. You'll probably want to read over this code carefully to see how all of them are being used.</p> <h2>SEE ALSO</h2>
<p>Test::Harness</p>
