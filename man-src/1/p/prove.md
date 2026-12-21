---

title: "prove(1)"
name: "prove"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prove/"
description: "prove – Run tests through a TAP harness."
---

<p>prove – Run tests through a TAP harness.</p> <h2>USAGE</h2>
<pre> prove [options] [files or directories]
</pre> <h2>OPTIONS</h2>
<p>Boolean options:</p>

<pre> -v,  --verbose         Print all test lines.  Also sets TEST_VERBOSE
 -l,  --lib             Add 'lib' to the path for your tests (-Ilib).
 -b,  --blib            Add 'blib/lib' and 'blib/arch' to the path for
                        your tests
 -s,  --shuffle         Run the tests in random order.
 -c,  --color           Colored test output (default).
      --nocolor         Do not color test output.
      --count           Show the X/Y test count when not verbose
                        (default)
      --nocount         Disable the X/Y test count.
 -D   --dry             Dry run. Show test that would have run.
 -f,  --failures        Show failed tests.
 -o,  --comments        Show comments.
      --ignore-exit     Ignore exit status from test scripts.
 -m,  --merge           Merge test scripts' STDERR with their STDOUT.
 -r,  --recurse         Recursively descend into directories.
      --reverse         Run the tests in reverse order.
 -q,  --quiet           Suppress some test output while running tests.
 -Q,  --QUIET           Only print summary results.
 -p,  --parse           Show full list of TAP parse errors, if any.
      --directives      Only show results with TODO or SKIP directives.
      --timer           Print elapsed time after each test.
      --trap            Trap Ctrl-C and print summary on interrupt.
      --normalize       Normalize TAP output in verbose output
 -T                     Enable tainting checks.
 -t                     Enable tainting warnings.
 -W                     Enable fatal warnings.
 -w                     Enable warnings.
 -h,  --help            Display this help
 -?,                    Display this help
 -V,  --version         Display the version
 -H,  --man             Longer manpage for prove
      --norc            Don't process default .proverc
</pre>
<p>Options that take arguments:</p>

<pre> -I                     Library paths to include.
 -P                     Load plugin (searches App::Prove::Plugin::*.)
 -M                     Load a module.
 -e,  --exec            Interpreter to run the tests ('' for compiled
                        tests.)
      --ext             Set the extension for tests (default '.t')
      --harness         Define test harness to use.  See TAP::Harness.
      --formatter       Result formatter to use. See FORMATTERS.
      --source          Load and/or configure a SourceHandler. See
                        SOURCE HANDLERS.
 -a,  --archive out.tgz Store the resulting TAP in an archive file.
 -j,  --jobs N          Run N test jobs in parallel (try 9.)
      --state=opts      Control prove's persistent state.
      --statefile=file  Use `file` instead of `.prove` for state
      --rc=rcfile       Process options from rcfile
      --rules           Rules for parallel vs sequential processing.
</pre> <h2>NOTES</h2> <h3>.proverc</h3>
<p>If <i>~/.proverc</i> or <i>./.proverc</i> exist they will be read and any options they contain processed before the command line options. Options in <i>.proverc</i> are specified in the same way as command line options:</p>

<pre>    # .proverc
    --state=hot,fast,save
    -j9
</pre>
<p>Additional option files may be specified with the &quot;--rc&quot; option. Default option file processing is disabled by the &quot;--norc&quot; option.</p>
<p>Under Windows and VMS the option file is named <i>_proverc</i> rather than <i>.proverc</i> and is sought only in the current directory.</p> <h3>Reading from &quot;STDIN&quot;</h3>
<p>If you have a list of tests (or URLs, or anything else you want to test) in a file, you can add them to your tests by using a '-':</p>

<pre> prove - &lt; my_list_of_things_to_test.txt
</pre>
<p>See the &quot;README&quot; in the &quot;examples&quot; directory of this distribution.</p> <h3>Default Test Directory</h3>
<p>If no files or directories are supplied, &quot;prove&quot; looks for all files matching the pattern &quot;t/*.t&quot;.</p> <h3>Colored Test Output</h3>
<p>Colored test output using TAP::Formatter::Color is the default, but if output is not to a terminal, color is disabled. You can override this by adding the &quot;--color&quot; switch.</p>
<p>Color support requires Term::ANSIColor and, on windows platforms, also Win32::Console::ANSI. If the necessary module(s) are not installed colored output will not be available.</p> <h3>Exit Code</h3>
<p>If the tests fail &quot;prove&quot; will exit with non-zero status.</p> <h3>Arguments to Tests</h3>
<p>It is possible to supply arguments to tests. To do so separate them from prove's own arguments with the arisdottle, '::'. For example</p>

<pre> prove -v t/mytest.t :: --url http://example.com
</pre>
<p>would run <i>t/mytest.t</i> with the options '--url http://example.com'. When running multiple tests they will each receive the same arguments.</p> <h3>&quot;--exec&quot;</h3>
<p>Normally you can just pass a list of Perl tests and the harness will know how to execute them. However, if your tests are not written in Perl or if you want all tests invoked exactly the same way, use the &quot;-e&quot;, or &quot;--exec&quot; switch:</p>

<pre> prove --exec '/usr/bin/ruby -w' t/
 prove --exec '/usr/bin/perl -Tw -mstrict -Ilib' t/
 prove --exec '/path/to/my/customer/exec'
</pre> <h3>&quot;--merge&quot;</h3>
<p>If you need to make sure your diagnostics are displayed in the correct order relative to test results you can use the &quot;--merge&quot; option to merge the test scripts' STDERR into their STDOUT.</p>
<p>This guarantees that STDOUT (where the test results appear) and STDERR (where the diagnostics appear) will stay in sync. The harness will display any diagnostics your tests emit on STDERR.</p>
<p>Caveat: this is a bit of a kludge. In particular note that if anything that appears on STDERR looks like a test result the test harness will get confused. Use this option only if you understand the consequences and can live with the risk.</p> <h3>&quot;--trap&quot;</h3>
<p>The &quot;--trap&quot; option will attempt to trap SIGINT (Ctrl-C) during a test run and display the test summary even if the run is interrupted</p> <h3>&quot;--state&quot;</h3>
<p>You can ask &quot;prove&quot; to remember the state of previous test runs and select and/or order the tests to be run based on that saved state.</p>
<p>The &quot;--state&quot; switch requires an argument which must be a comma separated list of one or more of the following options.</p>
<dl> 
<dt>&quot;last&quot;</dt> 
<dd>Run the same tests as the last time the state was saved. This makes it possible, for example, to recreate the ordering of a shuffled test.  <pre>    # Run all tests in random order
    $ prove -b --state=save --shuffle
    # Run them again in the same order
    $ prove -b --state=last
    </pre> </dd> 
<dt>&quot;failed&quot;</dt> 
<dd>Run only the tests that failed on the last run.  <pre>    # Run all tests
    $ prove -b --state=save
    # Run failures
    $ prove -b --state=failed
    </pre> <p>If you also specify the &quot;save&quot; option newly passing tests will be excluded from subsequent runs.</p>  <pre>    # Repeat until no more failures
    $ prove -b --state=failed,save
    </pre> </dd> 
<dt>&quot;passed&quot;</dt> 
<dd>Run only the passed tests from last time. Useful to make sure that no new problems have been introduced.</dd> 
<dt>&quot;all&quot;</dt> 
<dd>Run all tests in normal order. Multiple options may be specified, so to run all tests with the failures from last time first:  <pre>    $ prove -b --state=failed,all,save
    </pre> </dd> 
<dt>&quot;hot&quot;</dt> 
<dd>Run the tests that most recently failed first. The last failure time of each test is stored. The &quot;hot&quot; option causes tests to be run in most-recent- failure order.  <pre>    $ prove -b --state=hot,save
    </pre> <p>Tests that have never failed will not be selected. To run all tests with the most recently failed first use</p>  <pre>    $ prove -b --state=hot,all,save
    </pre> <p>This combination of options may also be specified thus</p>  <pre>    $ prove -b --state=adrian
    </pre> </dd> 
<dt>&quot;todo&quot;</dt> 
<dd>Run any tests with todos.</dd> 
<dt>&quot;slow&quot;</dt> 
<dd>Run the tests in slowest to fastest order. This is useful in conjunction with the &quot;-j&quot; parallel testing switch to ensure that your slowest tests start running first.  <pre>    $ prove -b --state=slow -j9
    </pre> </dd> 
<dt>&quot;fast&quot;</dt> 
<dd>Run test tests in fastest to slowest order.</dd> 
<dt>&quot;new&quot;</dt> 
<dd>Run the tests in newest to oldest order based on the modification times of the test scripts.</dd> 
<dt>&quot;old&quot;</dt> 
<dd>Run the tests in oldest to newest order.</dd> 
<dt>&quot;fresh&quot;</dt> 
<dd>Run those test scripts that have been modified since the last test run.</dd> 
<dt>&quot;save&quot;</dt> 
<dd>Save the state on exit. The state is stored in a file called <i>.prove</i> (<i>_prove</i> on Windows and VMS) in the current directory.</dd>
</dl>
<p>The &quot;--state&quot; switch may be used more than once.</p>

<pre>    $ prove -b --state=hot --state=all,save
</pre> <h3>--rules</h3>
<p>The &quot;--rules&quot; option is used to control which tests are run sequentially and which are run in parallel, if the &quot;--jobs&quot; option is specified. The option may be specified multiple times, and the order matters.</p>
<p>The most practical use is likely to specify that some tests are not &quot;parallel-ready&quot;. Since mentioning a file with --rules doesn't cause it to be selected to run as a test, you can &quot;set and forget&quot; some rules preferences in your .proverc file. Then you'll be able to take maximum advantage of the performance benefits of parallel testing, while some exceptions are still run in parallel.</p>
<p><i>--rules examples</i></p>

<pre>    # All tests are allowed to run in parallel, except those starting with &quot;p&quot;
    --rules='seq=t/p*.t' --rules='par=**'
    # All tests must run in sequence except those starting with &quot;p&quot;, which should be run parallel
    --rules='par=t/p*.t'
</pre>
<p><i>--rules resolution</i></p>
<ul> <li>By default, all tests are eligible to be run in parallel. Specifying any of your own rules removes this one.</li> <li>&quot;First match wins&quot;. The first rule that matches a test will be the one that applies.</li> <li>Any test which does not match a rule will be run in sequence at the end of the run.</li> <li>The existence of a rule does not imply selecting a test. You must still specify the tests to run.</li> <li>Specifying a rule to allow tests to run in parallel does not make them run in parallel. You still need specify the number of parallel &quot;jobs&quot; in your Harness object.</li>
</ul>
<p><i>--rules Glob-style pattern matching</i></p>
<p>We implement our own glob-style pattern matching for --rules. Here are the supported patterns:</p>

<pre>    ** is any number of characters, including /, within a pathname
    * is zero or more characters within a filename/directory name
    ? is exactly one character within a filename/directory name
    {foo,bar,baz} is any of foo, bar or baz.
    \ is an escape character
</pre>
<p><i>More advanced specifications for parallel vs sequence run rules</i></p>
<p>If you need more advanced management of what runs in parallel vs in sequence, see the associated 'rules' documentation in TAP::Harness and TAP::Parser::Scheduler. If what's possible directly through &quot;prove&quot; is not sufficient, you can write your own harness to access these features directly.</p> <h3>@INC</h3>
<p>prove introduces a separation between &quot;options passed to the perl which runs prove&quot; and &quot;options passed to the perl which runs tests&quot;; this distinction is by design. Thus the perl which is running a test starts with the default @INC. Additional library directories can be added via the &quot;PERL5LIB&quot; environment variable, via -Ifoo in &quot;PERL5OPT&quot; or via the &quot;-Ilib&quot; option to <i>prove</i>.</p> <h3>Taint Mode</h3>
<p>Normally when a Perl program is run in taint mode the contents of the &quot;PERL5LIB&quot; environment variable do not appear in @INC.</p>
<p>Because &quot;PERL5LIB&quot; is often used during testing to add build directories to @INC prove passes the names of any directories found in &quot;PERL5LIB&quot; as -I switches. The net effect of this is that &quot;PERL5LIB&quot; is honoured even when prove is run in taint mode.</p> <h2>FORMATTERS</h2>
<p>You can load a custom TAP::Parser::Formatter:</p>

<pre>  prove --formatter MyFormatter
</pre> <h2>SOURCE HANDLERS</h2>
<p>You can load custom TAP::Parser::SourceHandlers, to change the way the parser interprets particular <i>sources</i> of TAP.</p>

<pre>  prove --source MyHandler --source YetAnother t
</pre>
<p>If you want to provide config to the source you can use:</p>

<pre>  prove --source MyCustom \
        --source Perl --perl-option 'foo=bar baz' --perl-option avg=0.278 \
        --source File --file-option extensions=.txt --file-option extensions=.tmp t
        --source pgTAP --pgtap-option pset=format=html --pgtap-option pset=border=2
</pre>
<p>Each &quot;--$source-option&quot; option must specify a key/value pair separated by an &quot;=&quot;. If an option can take multiple values, just specify it multiple times, as with the &quot;extensions=&quot; examples above. If the option should be a hash reference, specify the value as a second pair separated by a &quot;=&quot;, as in the &quot;pset=&quot; examples above (escape &quot;=&quot; with a backslash).</p>
<p>All &quot;--sources&quot; are combined into a hash, and passed to &quot;new&quot; in TAP::Harness's &quot;sources&quot; parameter.</p>
<p>See TAP::Parser::IteratorFactory for more details on how configuration is passed to <i>SourceHandlers</i>.</p> <h2>PLUGINS</h2>
<p>Plugins can be loaded using the &quot;-P<i>plugin</i>&quot; syntax, eg:</p>

<pre>  prove -PMyPlugin
</pre>
<p>This will search for a module named &quot;App::Prove::Plugin::MyPlugin&quot;, or failing that, &quot;MyPlugin&quot;. If the plugin can't be found, &quot;prove&quot; will complain &amp; exit.</p>
<p>You can pass arguments to your plugin by appending &quot;=arg1,arg2,etc&quot; to the plugin name:</p>

<pre>  prove -PMyPlugin=fou,du,fafa
</pre>
<p>Please check individual plugin documentation for more details.</p> <h3>Available Plugins</h3>
<p>For an up-to-date list of plugins available, please check CPAN:</p>
<p>&lt;https://metacpan.org/search?q=App%3A%3AProve+Plugin&gt;</p> <h3>Writing Plugins</h3>
<p>Please see &quot;PLUGINS&quot; in App::Prove.</p>
