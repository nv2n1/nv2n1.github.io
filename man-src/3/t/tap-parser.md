---
title: "TAP::Parser(3)"
name: "tap-parser"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser/"
description: "TAP::Parser – Parse TAP output"
---

<p>TAP::Parser – Parse TAP output</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>    use TAP::Parser;
    my $parser = TAP::Parser-&gt;new( { source =&gt; $source } );
    while ( my $result = $parser-&gt;next ) {
        print $result-&gt;as_string;
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;TAP::Parser&quot; is designed to produce a proper parse of TAP output. For an example of how to run tests through this module, see the simple harnesses &quot;examples/&quot;.</p>
<p>There's a wiki dedicated to the Test Anything Protocol:</p>
<p>&lt;http://testanything.org&gt;</p>
<p>It includes the TAP::Parser Cookbook:</p>
<p>&lt;http://testanything.org/testing-with-tap/perl/tap::parser-cookbook.html&gt;</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre> my $parser = TAP::Parser-&gt;new(\%args);
</pre>
<p>Returns a new &quot;TAP::Parser&quot; object.</p>
<p>The arguments should be a hashref with <i>one</i> of the following keys:</p>
<ul> <li>&quot;source&quot; <p><i>CHANGED in 3.18</i></p> <p>This is the preferred method of passing input to the constructor.</p> <p>The &quot;source&quot; is used to create a TAP::Parser::Source that is passed to the &quot;iterator_factory_class&quot; which in turn figures out how to handle the source and creates a &lt;TAP::Parser::Iterator&gt; for it. The iterator is used by the parser to read in the TAP stream.</p> <p>To configure the <i>IteratorFactory</i> use the &quot;sources&quot; parameter below.</p> <p>Note that &quot;source&quot;, &quot;tap&quot; and &quot;exec&quot; are <i>mutually exclusive</i>.</p> </li> <li>&quot;tap&quot; <p><i>CHANGED in 3.18</i></p> <p>The value should be the complete TAP output.</p> <p>The <i>tap</i> is used to create a TAP::Parser::Source that is passed to the &quot;iterator_factory_class&quot; which in turn figures out how to handle the source and creates a &lt;TAP::Parser::Iterator&gt; for it. The iterator is used by the parser to read in the TAP stream.</p> <p>To configure the <i>IteratorFactory</i> use the &quot;sources&quot; parameter below.</p> <p>Note that &quot;source&quot;, &quot;tap&quot; and &quot;exec&quot; are <i>mutually exclusive</i>.</p> </li> <li>&quot;exec&quot; <p>Must be passed an array reference.</p> <p>The <i>exec</i> array ref is used to create a TAP::Parser::Source that is passed to the &quot;iterator_factory_class&quot; which in turn figures out how to handle the source and creates a &lt;TAP::Parser::Iterator&gt; for it. The iterator is used by the parser to read in the TAP stream.</p> <p>By default the TAP::Parser::SourceHandler::Executable class will create a TAP::Parser::Iterator::Process object to handle the source. This passes the array reference strings as command arguments to IPC::Open3::open3:</p>  <pre> exec =&gt; [ '/usr/bin/ruby', 't/my_test.rb' ]
    </pre> <p>If any &quot;test_args&quot; are given they will be appended to the end of the command argument list.</p> <p>To configure the <i>IteratorFactory</i> use the &quot;sources&quot; parameter below.</p> <p>Note that &quot;source&quot;, &quot;tap&quot; and &quot;exec&quot; are <i>mutually exclusive</i>.</p> </li>
</ul>
<p>The following keys are optional.</p>
<ul> <li>&quot;sources&quot; <p><i>NEW to 3.18</i>.</p> <p>If set, &quot;sources&quot; must be a hashref containing the names of the TAP::Parser::SourceHandlers to load and/or configure. The values are a hash of configuration that will be accessible to the source handlers via &quot;config_for&quot; in TAP::Parser::Source.</p> <p>For example:</p>  <pre>  sources =&gt; {
    Perl =&gt; { exec =&gt; '/path/to/custom/perl' },
    File =&gt; { extensions =&gt; [ '.tap', '.txt' ] },
    MyCustom =&gt; { some =&gt; 'config' },
  }
    </pre> <p>This will cause &quot;TAP::Parser&quot; to pass custom configuration to two of the built- in source handlers - TAP::Parser::SourceHandler::Perl, TAP::Parser::SourceHandler::File - and attempt to load the &quot;MyCustom&quot; class. See &quot;load_handlers&quot; in TAP::Parser::IteratorFactory for more detail.</p> <p>The &quot;sources&quot; parameter affects how &quot;source&quot;, &quot;tap&quot; and &quot;exec&quot; parameters are handled.</p> <p>See TAP::Parser::IteratorFactory, TAP::Parser::SourceHandler and subclasses for more details.</p> </li> <li>&quot;callback&quot; <p>If present, each callback corresponding to a given result type will be called with the result as the argument if the &quot;run&quot; method is used:</p>  <pre> my %callbacks = (
     test    =&gt; \&amp;test_callback,
     plan    =&gt; \&amp;plan_callback,
     comment =&gt; \&amp;comment_callback,
     bailout =&gt; \&amp;bailout_callback,
     unknown =&gt; \&amp;unknown_callback,
 );
 my $aggregator = TAP::Parser::Aggregator-&gt;new;
 for my $file ( @test_files ) {
     my $parser = TAP::Parser-&gt;new(
         {
             source    =&gt; $file,
             callbacks =&gt; \%callbacks,
         }
     );
     $parser-&gt;run;
     $aggregator-&gt;add( $file, $parser );
 }
    </pre> </li> <li>&quot;switches&quot; <p>If using a Perl file as a source, optional switches may be passed which will be used when invoking the perl executable.</p>  <pre> my $parser = TAP::Parser-&gt;new( {
     source   =&gt; $test_file,
     switches =&gt; [ '-Ilib' ],
 } );
    </pre> </li> <li>&quot;test_args&quot; <p>Used in conjunction with the &quot;source&quot; and &quot;exec&quot; option to supply a reference to an @ARGV style array of arguments to pass to the test program.</p> </li> <li>&quot;spool&quot; <p>If passed a filehandle will write a copy of all parsed TAP to that handle.</p> </li> <li>&quot;merge&quot; <p>If false, STDERR is not captured (though it is 'relayed' to keep it somewhat synchronized with STDOUT.)</p> <p>If true, STDERR and STDOUT are the same filehandle. This may cause breakage if STDERR contains anything resembling TAP format, but does allow exact synchronization.</p> <p>Subtleties of this behavior may be platform-dependent and may change in the future.</p> </li> <li>&quot;grammar_class&quot; <p>This option was introduced to let you easily customize which <i>grammar</i> class the parser should use. It defaults to TAP::Parser::Grammar.</p> <p>See also &quot;make_grammar&quot;.</p> </li> <li>&quot;result_factory_class&quot; <p>This option was introduced to let you easily customize which <i>result</i> factory class the parser should use. It defaults to TAP::Parser::ResultFactory.</p> <p>See also &quot;make_result&quot;.</p> </li> <li>&quot;iterator_factory_class&quot; <p><i>CHANGED in 3.18</i></p> <p>This option was introduced to let you easily customize which <i>iterator</i> factory class the parser should use. It defaults to TAP::Parser::IteratorFactory.</p> </li>
</ul> <h3>Instance Methods</h3>
<p><i>&quot;next&quot;</i><i></i></p>

<pre>  my $parser = TAP::Parser-&gt;new( { source =&gt; $file } );
  while ( my $result = $parser-&gt;next ) {
      print $result-&gt;as_string, &quot;\n&quot;;
  }
</pre>
<p>This method returns the results of the parsing, one result at a time. Note that it is destructive. You can't rewind and examine previous results.</p>
<p>If callbacks are used, they will be issued before this call returns.</p>
<p>Each result returned is a subclass of TAP::Parser::Result. See that module and related classes for more information on how to use them.</p>
<p><i>&quot;run&quot;</i><i></i></p>

<pre>  $parser-&gt;run;
</pre>
<p>This method merely runs the parser and parses all of the TAP.</p>
<p><i>&quot;make_grammar&quot;</i><i></i></p>
<p>Make a new TAP::Parser::Grammar object and return it. Passes through any arguments given.</p>
<p>The &quot;grammar_class&quot; can be customized, as described in &quot;new&quot;.</p>
<p><i>&quot;make_result&quot;</i><i></i></p>
<p>Make a new TAP::Parser::Result object using the parser's TAP::Parser::ResultFactory, and return it. Passes through any arguments given.</p>
<p>The &quot;result_factory_class&quot; can be customized, as described in &quot;new&quot;.</p>
<p><i>&quot;make_iterator_factory&quot;</i><i></i></p>
<p><i>NEW to 3.18</i>.</p>
<p>Make a new TAP::Parser::IteratorFactory object and return it. Passes through any arguments given.</p>
<p>&quot;iterator_factory_class&quot; can be customized, as described in &quot;new&quot;.</p> <h2>INDIVIDUAL RESULTS</h2>
<p>If you've read this far in the docs, you've seen this:</p>

<pre>    while ( my $result = $parser-&gt;next ) {
        print $result-&gt;as_string;
    }
</pre>
<p>Each result returned is a TAP::Parser::Result subclass, referred to as <i>result types</i>.</p> <h3>Result types</h3>
<p>Basically, you fetch individual results from the TAP. The six types, with examples of each, are as follows:</p>
<ul> <li>Version  <pre> TAP version 12
    </pre> </li> <li>Plan  <pre> 1..42
    </pre> </li> <li>Pragma  <pre> pragma +strict
    </pre> </li> <li>Test  <pre> ok 3 - We should start with some foobar!
    </pre> </li> <li>Comment  <pre> # Hope we don't use up the foobar.
    </pre> </li> <li>Bailout  <pre> Bail out!  We ran out of foobar!
    </pre> </li> <li>Unknown  <pre> ... yo, this ain't TAP! ...
    </pre> </li>
</ul>
<p>Each result fetched is a result object of a different type. There are common methods to each result object and different types may have methods unique to their type. Sometimes a type method may be overridden in a subclass, but its use is guaranteed to be identical.</p> <h3>Common type methods</h3>
<p><i>&quot;type&quot;</i><i></i></p>
<p>Returns the type of result, such as &quot;comment&quot; or &quot;test&quot;.</p>
<p><i>&quot;as_string&quot;</i><i></i></p>
<p>Prints a string representation of the token. This might not be the exact output, however. Tests will have test numbers added if not present, TODO and SKIP directives will be capitalized and, in general, things will be cleaned up. If you need the original text for the token, see the &quot;raw&quot; method.</p>
<p><i>&quot;raw&quot;</i><i></i></p>
<p>Returns the original line of text which was parsed.</p>
<p><i>&quot;is_plan&quot;</i><i></i></p>
<p>Indicates whether or not this is the test plan line.</p>
<p><i>&quot;is_test&quot;</i><i></i></p>
<p>Indicates whether or not this is a test line.</p>
<p><i>&quot;is_comment&quot;</i><i></i></p>
<p>Indicates whether or not this is a comment. Comments will generally only appear in the TAP stream if STDERR is merged to STDOUT. See the &quot;merge&quot; option.</p>
<p><i>&quot;is_bailout&quot;</i><i></i></p>
<p>Indicates whether or not this is bailout line.</p>
<p><i>&quot;is_yaml&quot;</i><i></i></p>
<p>Indicates whether or not the current item is a YAML block.</p>
<p><i>&quot;is_unknown&quot;</i><i></i></p>
<p>Indicates whether or not the current line could be parsed.</p>
<p><i>&quot;is_ok&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_ok ) { ... }
</pre>
<p>Reports whether or not a given result has passed. Anything which is <b>not</b> a test result returns true. This is merely provided as a convenient shortcut which allows you to do this:</p>

<pre> my $parser = TAP::Parser-&gt;new( { source =&gt; $source } );
 while ( my $result = $parser-&gt;next ) {
     # only print failing results
     print $result-&gt;as_string unless $result-&gt;is_ok;
 }
</pre> <h3>&quot;plan&quot; methods</h3>
<pre> if ( $result-&gt;is_plan ) { ... }
</pre>
<p>If the above evaluates as true, the following methods will be available on the $result object.</p>
<p><i>&quot;plan&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_plan ) {
     print $result-&gt;plan;
  }
</pre>
<p>This is merely a synonym for &quot;as_string&quot;.</p>
<p><i>&quot;directive&quot;</i><i></i></p>

<pre> my $directive = $result-&gt;directive;
</pre>
<p>If a SKIP directive is included with the plan, this method will return it.</p>

<pre> 1..0 # SKIP: why bother?
</pre>
<p><i>&quot;explanation&quot;</i><i></i></p>

<pre> my $explanation = $result-&gt;explanation;
</pre>
<p>If a SKIP directive was included with the plan, this method will return the explanation, if any.</p> <h3>&quot;pragma&quot; methods</h3>
<pre> if ( $result-&gt;is_pragma ) { ... }
</pre>
<p>If the above evaluates as true, the following methods will be available on the $result object.</p>
<p><i>&quot;pragmas&quot;</i><i></i></p>
<p>Returns a list of pragmas each of which is a + or - followed by the pragma name.</p> <h3>&quot;comment&quot; methods</h3>
<pre> if ( $result-&gt;is_comment ) { ... }
</pre>
<p>If the above evaluates as true, the following methods will be available on the $result object.</p>
<p><i>&quot;comment&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_comment ) {
      my $comment = $result-&gt;comment;
      print &quot;I have something to say:  $comment&quot;;
  }
</pre> <h3>&quot;bailout&quot; methods</h3>
<pre> if ( $result-&gt;is_bailout ) { ... }
</pre>
<p>If the above evaluates as true, the following methods will be available on the $result object.</p>
<p><i>&quot;explanation&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_bailout ) {
      my $explanation = $result-&gt;explanation;
      print &quot;We bailed out because ($explanation)&quot;;
  }
</pre>
<p>If, and only if, a token is a bailout token, you can get an &quot;explanation&quot; via this method. The explanation is the text after the mystical &quot;Bail out!&quot; words which appear in the tap output.</p> <h3>&quot;unknown&quot; methods</h3>
<pre> if ( $result-&gt;is_unknown ) { ... }
</pre>
<p>There are no unique methods for unknown results.</p> <h3>&quot;test&quot; methods</h3>
<pre> if ( $result-&gt;is_test ) { ... }
</pre>
<p>If the above evaluates as true, the following methods will be available on the $result object.</p>
<p><i>&quot;ok&quot;</i><i></i></p>

<pre>  my $ok = $result-&gt;ok;
</pre>
<p>Returns the literal text of the &quot;ok&quot; or &quot;not ok&quot; status.</p>
<p><i>&quot;number&quot;</i><i></i></p>

<pre>  my $test_number = $result-&gt;number;
</pre>
<p>Returns the number of the test, even if the original TAP output did not supply that number.</p>
<p><i>&quot;description&quot;</i><i></i></p>

<pre>  my $description = $result-&gt;description;
</pre>
<p>Returns the description of the test, if any. This is the portion after the test number but before the directive.</p>
<p><i>&quot;directive&quot;</i><i></i></p>

<pre>  my $directive = $result-&gt;directive;
</pre>
<p>Returns either &quot;TODO&quot; or &quot;SKIP&quot; if either directive was present for a test line.</p>
<p><i>&quot;explanation&quot;</i><i></i></p>

<pre>  my $explanation = $result-&gt;explanation;
</pre>
<p>If a test had either a &quot;TODO&quot; or &quot;SKIP&quot; directive, this method will return the accompanying explanation, if present.</p>

<pre>  not ok 17 - 'Pigs can fly' # TODO not enough acid
</pre>
<p>For the above line, the explanation is <i>not enough acid</i>.</p>
<p><i>&quot;is_ok&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_ok ) { ... }
</pre>
<p>Returns a boolean value indicating whether or not the test passed. Remember that for TODO tests, the test always passes.</p>
<p><b>Note:</b> this was formerly &quot;passed&quot;. The latter method is deprecated and will issue a warning.</p>
<p><i>&quot;is_actual_ok&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_actual_ok ) { ... }
</pre>
<p>Returns a boolean value indicating whether or not the test passed, regardless of its TODO status.</p>
<p><b>Note:</b> this was formerly &quot;actual_passed&quot;. The latter method is deprecated and will issue a warning.</p>
<p><i>&quot;is_unplanned&quot;</i><i></i></p>

<pre>  if ( $test-&gt;is_unplanned ) { ... }
</pre>
<p>If a test number is greater than the number of planned tests, this method will return true. Unplanned tests will <i>always</i> return false for &quot;is_ok&quot;, regardless of whether or not the test &quot;has_todo&quot; (see TAP::Parser::Result::Test for more information about this).</p>
<p><i>&quot;has_skip&quot;</i><i></i></p>

<pre>  if ( $result-&gt;has_skip ) { ... }
</pre>
<p>Returns a boolean value indicating whether or not this test had a SKIP directive.</p>
<p><i>&quot;has_todo&quot;</i><i></i></p>

<pre>  if ( $result-&gt;has_todo ) { ... }
</pre>
<p>Returns a boolean value indicating whether or not this test had a TODO directive.</p>
<p>Note that TODO tests <i>always</i> pass. If you need to know whether or not they really passed, check the &quot;is_actual_ok&quot; method.</p>
<p><i>&quot;in_todo&quot;</i><i></i></p>

<pre>  if ( $parser-&gt;in_todo ) { ... }
</pre>
<p>True while the most recent result was a TODO. Becomes true before the TODO result is returned and stays true until just before the next non- TODO test is returned.</p> <h2>TOTAL RESULTS</h2>
<p>After parsing the TAP, there are many methods available to let you dig through the results and determine what is meaningful to you.</p> <h3>Individual Results</h3>
<p>These results refer to individual tests which are run.</p>
<p><i>&quot;passed&quot;</i><i></i></p>

<pre> my @passed = $parser-&gt;passed; # the test numbers which passed
 my $passed = $parser-&gt;passed; # the number of tests which passed
</pre>
<p>This method lets you know which (or how many) tests passed. If a test failed but had a TODO directive, it will be counted as a passed test.</p>
<p><i>&quot;failed&quot;</i><i></i></p>

<pre> my @failed = $parser-&gt;failed; # the test numbers which failed
 my $failed = $parser-&gt;failed; # the number of tests which failed
</pre>
<p>This method lets you know which (or how many) tests failed. If a test passed but had a TODO directive, it will <b>NOT</b> be counted as a failed test.</p>
<p><i>&quot;actual_passed&quot;</i><i></i></p>

<pre> # the test numbers which actually passed
 my @actual_passed = $parser-&gt;actual_passed;
 # the number of tests which actually passed
 my $actual_passed = $parser-&gt;actual_passed;
</pre>
<p>This method lets you know which (or how many) tests actually passed, regardless of whether or not a TODO directive was found.</p>
<p><i>&quot;actual_ok&quot;</i><i></i></p>
<p>This method is a synonym for &quot;actual_passed&quot;.</p>
<p><i>&quot;actual_failed&quot;</i><i></i></p>

<pre> # the test numbers which actually failed
 my @actual_failed = $parser-&gt;actual_failed;
 # the number of tests which actually failed
 my $actual_failed = $parser-&gt;actual_failed;
</pre>
<p>This method lets you know which (or how many) tests actually failed, regardless of whether or not a TODO directive was found.</p>
<p><i>&quot;todo&quot;</i><i></i></p>

<pre> my @todo = $parser-&gt;todo; # the test numbers with todo directives
 my $todo = $parser-&gt;todo; # the number of tests with todo directives
</pre>
<p>This method lets you know which (or how many) tests had TODO directives.</p>
<p><i>&quot;todo_passed&quot;</i><i></i></p>

<pre> # the test numbers which unexpectedly succeeded
 my @todo_passed = $parser-&gt;todo_passed;
 # the number of tests which unexpectedly succeeded
 my $todo_passed = $parser-&gt;todo_passed;
</pre>
<p>This method lets you know which (or how many) tests actually passed but were declared as &quot;TODO&quot; tests.</p>
<p><i>&quot;todo_failed&quot;</i><i></i></p>

<pre>  # deprecated in favor of 'todo_passed'.  This method was horribly misnamed.
</pre>
<p>This was a badly misnamed method. It indicates which TODO tests unexpectedly succeeded. Will now issue a warning and call &quot;todo_passed&quot;.</p>
<p><i>&quot;skipped&quot;</i><i></i></p>

<pre> my @skipped = $parser-&gt;skipped; # the test numbers with SKIP directives
 my $skipped = $parser-&gt;skipped; # the number of tests with SKIP directives
</pre>
<p>This method lets you know which (or how many) tests had SKIP directives.</p> <h3>Pragmas</h3>
<p><i>&quot;pragma&quot;</i><i></i></p>
<p>Get or set a pragma. To get the state of a pragma:</p>

<pre>  if ( $p-&gt;pragma('strict') ) {
      # be strict
  }
</pre>
<p>To set the state of a pragma:</p>

<pre>  $p-&gt;pragma('strict', 1); # enable strict mode
</pre>
<p><i>&quot;pragmas&quot;</i><i></i></p>
<p>Get a list of all the currently enabled pragmas:</p>

<pre>  my @pragmas_enabled = $p-&gt;pragmas;
</pre> <h3>Summary Results</h3>
<p>These results are &quot;meta&quot; information about the total results of an individual test program.</p>
<p><i>&quot;plan&quot;</i><i></i></p>

<pre> my $plan = $parser-&gt;plan;
</pre>
<p>Returns the test plan, if found.</p>
<p><i>&quot;good_plan&quot;</i><i></i></p>
<p>Deprecated. Use &quot;is_good_plan&quot; instead.</p>
<p><i>&quot;is_good_plan&quot;</i><i></i></p>

<pre>  if ( $parser-&gt;is_good_plan ) { ... }
</pre>
<p>Returns a boolean value indicating whether or not the number of tests planned matches the number of tests run.</p>
<p><b>Note:</b> this was formerly &quot;good_plan&quot;. The latter method is deprecated and will issue a warning.</p>
<p>And since we're on that subject ...</p>
<p><i>&quot;tests_planned&quot;</i><i></i></p>

<pre>  print $parser-&gt;tests_planned;
</pre>
<p>Returns the number of tests planned, according to the plan. For example, a plan of '1..17' will mean that 17 tests were planned.</p>
<p><i>&quot;tests_run&quot;</i><i></i></p>

<pre>  print $parser-&gt;tests_run;
</pre>
<p>Returns the number of tests which actually were run. Hopefully this will match the number of &quot;$parser-&gt;tests_planned&quot;.</p>
<p><i>&quot;skip_all&quot;</i><i></i></p>
<p>Returns a true value (actually the reason for skipping) if all tests were skipped.</p>
<p><i>&quot;start_time&quot;</i><i></i></p>
<p>Returns the wall-clock time when the Parser was created.</p>
<p><i>&quot;end_time&quot;</i><i></i></p>
<p>Returns the wall-clock time when the end of TAP input was seen.</p>
<p><i>&quot;start_times&quot;</i><i></i></p>
<p>Returns the CPU times (like &quot;times&quot; in perlfunc when the Parser was created.</p>
<p><i>&quot;end_times&quot;</i><i></i></p>
<p>Returns the CPU times (like &quot;times&quot; in perlfunc when the end of TAP input was seen.</p>
<p><i>&quot;has_problems&quot;</i><i></i></p>

<pre>  if ( $parser-&gt;has_problems ) {
      ...
  }
</pre>
<p>This is a 'catch-all' method which returns true if any tests have currently failed, any TODO tests unexpectedly succeeded, or any parse errors occurred.</p>
<p><i>&quot;version&quot;</i><i></i></p>

<pre>  $parser-&gt;version;
</pre>
<p>Once the parser is done, this will return the version number for the parsed TAP. Version numbers were introduced with TAP version 13 so if no version number is found version 12 is assumed.</p>
<p><i>&quot;exit&quot;</i><i></i></p>

<pre>  $parser-&gt;exit;
</pre>
<p>Once the parser is done, this will return the exit status. If the parser ran an executable, it returns the exit status of the executable.</p>
<p><i>&quot;wait&quot;</i><i></i></p>

<pre>  $parser-&gt;wait;
</pre>
<p>Once the parser is done, this will return the wait status. If the parser ran an executable, it returns the wait status of the executable. Otherwise, this merely returns the &quot;exit&quot; status.</p> <h3>&quot;ignore_exit&quot;</h3>
<pre>  $parser-&gt;ignore_exit(1);
</pre>
<p>Tell the parser to ignore the exit status from the test when determining whether the test passed. Normally tests with non-zero exit status are considered to have failed even if all individual tests passed. In cases where it is not possible to control the exit value of the test script use this option to ignore it.</p>
<p><i>&quot;parse_errors&quot;</i><i></i></p>

<pre> my @errors = $parser-&gt;parse_errors; # the parser errors
 my $errors = $parser-&gt;parse_errors; # the number of parser_errors
</pre>
<p>Fortunately, all TAP output is perfect. In the event that it is not, this method will return parser errors. Note that a junk line which the parser does not recognize is &quot;not&quot; an error. This allows this parser to handle future versions of TAP. The following are all TAP errors reported by the parser:</p>
<ul> <li>Misplaced plan <p>The plan (for example, '1..5'), must only come at the beginning or end of the TAP output.</p> </li> <li>No plan <p>Gotta have a plan!</p> </li> <li>More than one plan  <pre> 1..3
 ok 1 - input file opened
 not ok 2 - first line of the input valid # todo some data
 ok 3 read the rest of the file
 1..3
    </pre> <p>Right. Very funny. Don't do that.</p> </li> <li>Test numbers out of sequence  <pre> 1..3
 ok 1 - input file opened
 not ok 2 - first line of the input valid # todo some data
 ok 2 read the rest of the file
    </pre> <p>That last test line above should have the number '3' instead of '2'.</p> <p>Note that it's perfectly acceptable for some lines to have test numbers and others to not have them. However, when a test number is found, it must be in sequence. The following is also an error:</p>  <pre> 1..3
 ok 1 - input file opened
 not ok - first line of the input valid # todo some data
 ok 2 read the rest of the file
    </pre> <p>But this is not:</p>  <pre> 1..3
 ok  - input file opened
 not ok - first line of the input valid # todo some data
 ok 3 read the rest of the file
    </pre> </li>
</ul>
<p><i>&quot;get_select_handles&quot;</i><i></i></p>
<p>Get an a list of file handles which can be passed to &quot;select&quot; to determine the readiness of this parser.</p>
<p><i>&quot;delete_spool&quot;</i><i></i></p>
<p>Delete and return the spool.</p>

<pre>  my $fh = $parser-&gt;delete_spool;
</pre> <h2>CALLBACKS</h2>
<p>As mentioned earlier, a &quot;callback&quot; key may be added to the &quot;TAP::Parser&quot; constructor. If present, each callback corresponding to a given result type will be called with the result as the argument if the &quot;run&quot; method is used. The callback is expected to be a subroutine reference (or anonymous subroutine) which is invoked with the parser result as its argument.</p>

<pre> my %callbacks = (
     test    =&gt; \&amp;test_callback,
     plan    =&gt; \&amp;plan_callback,
     comment =&gt; \&amp;comment_callback,
     bailout =&gt; \&amp;bailout_callback,
     unknown =&gt; \&amp;unknown_callback,
 );
 my $aggregator = TAP::Parser::Aggregator-&gt;new;
 for my $file ( @test_files ) {
     my $parser = TAP::Parser-&gt;new(
         {
             source    =&gt; $file,
             callbacks =&gt; \%callbacks,
         }
     );
     $parser-&gt;run;
     $aggregator-&gt;add( $file, $parser );
 }
</pre>
<p>Callbacks may also be added like this:</p>

<pre> $parser-&gt;callback( test =&gt; \&amp;test_callback );
 $parser-&gt;callback( plan =&gt; \&amp;plan_callback );
</pre>
<p>The following keys allowed for callbacks. These keys are case-sensitive.</p>
<ul> <li>&quot;test&quot; <p>Invoked if &quot;$result-&gt;is_test&quot; returns true.</p> </li> <li>&quot;version&quot; <p>Invoked if &quot;$result-&gt;is_version&quot; returns true.</p> </li> <li>&quot;plan&quot; <p>Invoked if &quot;$result-&gt;is_plan&quot; returns true.</p> </li> <li>&quot;comment&quot; <p>Invoked if &quot;$result-&gt;is_comment&quot; returns true.</p> </li> <li>&quot;bailout&quot; <p>Invoked if &quot;$result-&gt;is_unknown&quot; returns true.</p> </li> <li>&quot;yaml&quot; <p>Invoked if &quot;$result-&gt;is_yaml&quot; returns true.</p> </li> <li>&quot;unknown&quot; <p>Invoked if &quot;$result-&gt;is_unknown&quot; returns true.</p> </li> <li>&quot;ELSE&quot; <p>If a result does not have a callback defined for it, this callback will be invoked. Thus, if all of the previous result types are specified as callbacks, this callback will <i>never</i> be invoked.</p> </li> <li>&quot;ALL&quot; <p>This callback will always be invoked and this will happen for each result after one of the above callbacks is invoked. For example, if Term::ANSIColor is loaded, you could use the following to color your test output:</p>  <pre> my %callbacks = (
     test =&gt; sub {
         my $test = shift;
         if ( $test-&gt;is_ok &amp;&amp; not $test-&gt;directive ) {
             # normal passing test
             print color 'green';
         }
         elsif ( !$test-&gt;is_ok ) {    # even if it's TODO
             print color 'white on_red';
         }
         elsif ( $test-&gt;has_skip ) {
             print color 'white on_blue';
         }
         elsif ( $test-&gt;has_todo ) {
             print color 'white';
         }
     },
     ELSE =&gt; sub {
         # plan, comment, and so on (anything which isn't a test line)
         print color 'black on_white';
     },
     ALL =&gt; sub {
         # now print them
         print shift-&gt;as_string;
         print color 'reset';
         print &quot;\n&quot;;
     },
 );
    </pre> </li> <li>&quot;EOF&quot; <p>Invoked when there are no more lines to be parsed. Since there is no accompanying TAP::Parser::Result object the &quot;TAP::Parser&quot; object is passed instead.</p> </li>
</ul> <h2>TAP GRAMMAR</h2>
<p>If you're looking for an EBNF grammar, see TAP::Parser::Grammar.</p> <h2>BACKWARDS COMPATIBILITY</h2>
<p>The Perl-QA list attempted to ensure backwards compatibility with Test::Harness. However, there are some minor differences.</p> <h3>Differences</h3>
<ul> <li>TODO plans <p>A little-known feature of Test::Harness is that it supported TODO lists in the plan:</p>  <pre> 1..2 todo 2
 ok 1 - We have liftoff
 not ok 2 - Anti-gravity device activated
    </pre> <p>Under Test::Harness, test number 2 would <i>pass</i> because it was listed as a TODO test on the plan line. However, we are not aware of anyone actually using this feature and hard-coding test numbers is discouraged because it's very easy to add a test and break the test number sequence. This makes test suites very fragile. Instead, the following should be used:</p>  <pre> 1..2
 ok 1 - We have liftoff
 not ok 2 - Anti-gravity device activated # TODO
    </pre> </li> <li>'Missing' tests <p>It rarely happens, but sometimes a harness might encounter 'missing tests:</p>  <pre> ok 1
 ok 2
 ok 15
 ok 16
 ok 17
    </pre> <p>Test::Harness would report tests 3-14 as having failed. For the &quot;TAP::Parser&quot;, these tests are not considered failed because they've never run. They're reported as parse failures (tests out of sequence).</p> </li>
</ul> <h2>SUBCLASSING</h2>
<p>If you find you need to provide custom functionality (as you would have using Test::Harness::Straps), you're in luck: &quot;TAP::Parser&quot; and friends are designed to be easily plugged-into and/or subclassed.</p>
<p>Before you start, it's important to know a few things:</p>
<dl> 
<dt>1.</dt> 
<dd>All &quot;TAP::*&quot; objects inherit from TAP::Object.</dd> 
<dt>2.</dt> 
<dd>Many &quot;TAP::*&quot; classes have a <i>SUBCLASSING</i> section to guide you.</dd> 
<dt>3.</dt> 
<dd>Note that &quot;TAP::Parser&quot; is designed to be the central &quot;maker&quot; - ie: it is responsible for creating most new objects in the &quot;TAP::Parser::*&quot; namespace. <p>This makes it possible for you to have a single point of configuring what subclasses should be used, which means that in many cases you'll find you only need to sub-class one of the parser's components.</p> <p>The exception to this rule are <i>SourceHandlers</i> &amp; <i>Iterators</i>, but those are both created with customizable <i>IteratorFactory</i>.</p> </dd> 
<dt>4.</dt> 
<dd>By subclassing, you may end up overriding undocumented methods. That's not a bad thing per se, but be forewarned that undocumented methods may change without warning from one release to the next - we cannot guarantee backwards compatibility. If any <i>documented</i> method needs changing, it will be deprecated first, and changed in a later release.</dd>
</dl> <h3>Parser Components</h3>
<p><i>Sources</i></p>
<p>A TAP parser consumes input from a single <i>raw source</i> of TAP, which could come from anywhere (a file, an executable, a database, an IO handle, a URI, etc..). The source gets bundled up in a TAP::Parser::Source object which gathers some meta data about it. The parser then uses a TAP::Parser::IteratorFactory to determine which TAP::Parser::SourceHandler to use to turn the raw source into a stream of TAP by way of &quot;Iterators&quot;.</p>
<p>If you simply want &quot;TAP::Parser&quot; to handle a new source of TAP you probably don't need to subclass &quot;TAP::Parser&quot; itself. Rather, you'll need to create a new TAP::Parser::SourceHandler class, and just plug it into the parser using the <i>sources</i> param to &quot;new&quot;. Before you start writing one, read through TAP::Parser::IteratorFactory to get a feel for how the system works first.</p>
<p>If you find you really need to use your own iterator factory you can still do so without sub-classing &quot;TAP::Parser&quot; by setting &quot;iterator_factory_class&quot;.</p>
<p>If you just need to customize the objects on creation, subclass TAP::Parser and override &quot;make_iterator_factory&quot;.</p>
<p>Note that &quot;make_source&quot; &amp; &quot;make_perl_source&quot; have been <i>DEPRECATED</i> and are now removed.</p>
<p><i>Iterators</i></p>
<p>A TAP parser uses <i>iterators</i> to loop through the <i>stream</i> of TAP read in from the <i>source</i> it was given. There are a few types of Iterators available by default, all sub-classes of TAP::Parser::Iterator. Choosing which iterator to use is the responsibility of the <i>iterator factory</i>, though it simply delegates to the <i>Source Handler</i> it uses.</p>
<p>If you're writing your own TAP::Parser::SourceHandler, you may need to create your own iterators too. If so you'll need to subclass TAP::Parser::Iterator.</p>
<p>Note that &quot;make_iterator&quot; has been <i>DEPRECATED</i> and is now removed.</p>
<p><i>Results</i></p>
<p>A TAP parser creates TAP::Parser::Results as it iterates through the input <i>stream</i>. There are quite a few result types available; choosing which class to use is the responsibility of the <i>result factory</i>.</p>
<p>To create your own result types you have two options:</p>
<dl> 
<dt>option 1</dt> 
<dd>Subclass TAP::Parser::Result and register your new result type/class with the default TAP::Parser::ResultFactory.</dd> 
<dt>option 2</dt> 
<dd>Subclass TAP::Parser::ResultFactory itself and implement your own TAP::Parser::Result creation logic. Then you'll need to customize the class used by your parser by setting the &quot;result_factory_class&quot; parameter. See &quot;new&quot; for more details.</dd>
</dl>
<p>If you need to customize the objects on creation, subclass TAP::Parser and override &quot;make_result&quot;.</p>
<p><i>Grammar</i></p>
<p>TAP::Parser::Grammar is the heart of the parser. It tokenizes the TAP input <i>stream</i> and produces results. If you need to customize its behaviour you should probably familiarize yourself with the source first. Enough lecturing.</p>
<p>Subclass TAP::Parser::Grammar and customize your parser by setting the &quot;grammar_class&quot; parameter. See &quot;new&quot; for more details.</p>
<p>If you need to customize the objects on creation, subclass TAP::Parser and override &quot;make_grammar&quot;</p> <h2>ACKNOWLEDGMENTS</h2>
<p>All of the following have helped. Bug reports, patches, (im)moral support, or just words of encouragement have all been forthcoming.</p>
<ul> <li>Michael Schwern</li> <li>Andy Lester</li> <li>chromatic</li> <li>GEOFFR</li> <li>Shlomi Fish</li> <li>Torsten Schoenfeld</li> <li>Jerry Gay</li> <li>Aristotle</li> <li>Adam Kennedy</li> <li>Yves Orton</li> <li>Adrian Howard</li> <li>Sean &amp; Lil</li> <li>Andreas J. Koenig</li> <li>Florian Ragwitz</li> <li>Corion</li> <li>Mark Stosberg</li> <li>Matt Kraai</li> <li>David Wheeler</li> <li>Alex Vandiver</li> <li>Cosimo Streppone</li> <li>Ville Skyttä</li>
</ul> <h2>AUTHORS</h2>
<p>Curtis &quot;Ovid&quot; Poe &lt;ovid@cpan.org&gt;</p>
<p>Andy Armstong &lt;andy@hexten.net&gt;</p>
<p>Eric Wilhelm @ &lt;ewilhelm at cpan dot org&gt;</p>
<p>Michael Peters &lt;mpeters at plusthree dot com&gt;</p>
<p>Leif Eriksen &lt;leif dot eriksen at bigpond dot com&gt;</p>
<p>Steve Purkis &lt;spurkis@cpan.org&gt;</p>
<p>Nicholas Clark &lt;nick@ccl4.org&gt;</p>
<p>Lee Johnson &lt;notfadeaway at btinternet dot com&gt;</p>
<p>Philippe Bruhat &lt;book@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-harness@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Harness&gt;. We will be notified, and then you'll automatically be notified of progress on your bug as we make changes.</p>
<p>Obviously, bugs which include patches are best. If you prefer, you can patch against bleed by via anonymous checkout of the latest version:</p>

<pre> git clone git://github.com/Perl-Toolchain-Gang/Test-Harness.git
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2008 Curtis &quot;Ovid&quot; Poe, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
