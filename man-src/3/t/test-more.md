---
title: "Test::More(3)"
name: "test-more"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-more/"
description: "Test::More – yet another framework for writing test scripts"
---

<p>Test::More – yet another framework for writing test scripts</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More tests =&gt; 23;
  # or
  use Test::More skip_all =&gt; $reason;
  # or
  use Test::More;   # see done_testing()
  require_ok( 'Some::Module' );
  # Various ways to say "ok"
  ok($got eq $expected, $test_name);
  is  ($got, $expected, $test_name);
  isnt($got, $expected, $test_name);
  # Rather than print STDERR "# here's what went wrong\n"
  diag("here's what went wrong");
  like  ($got, qr/expected/, $test_name);
  unlike($got, qr/expected/, $test_name);
  cmp_ok($got, '==', $expected, $test_name);
  is_deeply($got_complex_structure, $expected_complex_structure, $test_name);
  SKIP: {
      skip $why, $how_many unless $have_some_feature;
      ok( foo(),       $test_name );
      is( foo(42), 23, $test_name );
  };
  TODO: {
      local $TODO = $why;
      ok( foo(),       $test_name );
      is( foo(42), 23, $test_name );
  };
  can_ok($module, @methods);
  isa_ok($object, $class);
  pass($test_name);
  fail($test_name);
  BAIL_OUT($why);
  # UNIMPLEMENTED!!!
  my @status = Test::More::status;</code></pre><h2>DESCRIPTION</h2>
<p><b>STOP!</b> If you're just getting started writing tests, have a look at Test2::Suite first.</p>
<p>This is a drop in replacement for Test::Simple which you can switch to once you get the hang of basic testing.</p>
<p>The purpose of this module is to provide a wide range of testing utilities. Various ways to say &quot;ok&quot; with better diagnostics, facilities to skip tests, test future features and compare complicated data structures. While you can do almost anything with a simple ok() function, it doesn't provide good diagnostic output.</p> <h3>I love it when a plan comes together</h3>
<p>Before anything else, you need a testing plan. This basically declares how many tests your script is going to run to protect against premature failure.</p>
<p>The preferred way to do this is to declare a plan when you &quot;use Test::More&quot;.</p>

<pre>  use Test::More tests =&gt; 23;
</pre>
<p>There are cases when you will not know beforehand how many tests your script is going to run. In this case, you can declare your tests at the end.</p>

<pre>  use Test::More;
  ... run your tests ...
  done_testing( $number_of_tests_run );
</pre>
<p><b>NOTE</b> done_testing() should never be called in an &quot;END { ... }&quot; block.</p>
<p>Sometimes you really don't know how many tests were run, or it's too difficult to calculate. In which case you can leave off $number_of_tests_run.</p>
<p>In some cases, you'll want to completely skip an entire testing script.</p>

<pre>  use Test::More skip_all =&gt; $skip_reason;
</pre>
<p>Your script will declare a skip with the reason why you skipped and exit immediately with a zero (success). See Test::Harness for details.</p>
<p>If you want to control what functions Test::More will export, you have to use the 'import' option. For example, to import everything but 'fail', you'd do:</p>

<pre>  use Test::More tests =&gt; 23, import =&gt; ['!fail'];
</pre>
<p>Alternatively, you can use the plan() function. Useful for when you have to calculate the number of tests.</p>

<pre>  use Test::More;
  plan tests =&gt; keys %Stuff * 3;
</pre>
<p>or for deciding between running the tests at all:</p>

<pre>  use Test::More;
  if( $^O eq 'MacOS' ) {
      plan skip_all =&gt; 'Test irrelevant on MacOS';
  }
  else {
      plan tests =&gt; 42;
  }
</pre>
<dl> 
<dt><b>done_testing</b></dt> 
<dd> <pre>    done_testing();
    done_testing($number_of_tests);
    </pre> <p>If you don't know how many tests you're going to run, you can issue the plan when you're done running tests.</p> <p>$number_of_tests is the same as plan(), it's the number of tests you expected to run. You can omit this, in which case the number of tests you ran doesn't matter, just the fact that your tests ran to conclusion.</p> <p>This is safer than and replaces the &quot;no_plan&quot; plan.</p> <p><b>Note:</b> You must never put done_testing() inside an &quot;END { ... }&quot; block. The plan is there to ensure your test does not exit before testing has completed. If you use an END block you completely bypass this protection.</p> </dd>
</dl> <h3>Test names</h3>
<p>By convention, each test is assigned a number in order. This is largely done automatically for you. However, it's often very useful to assign a name to each test. Which would you rather see:</p>

<pre>  ok 4
  not ok 5
  ok 6
</pre>
<p>or</p>

<pre>  ok 4 - basic multi-variable
  not ok 5 - simple exponential
  ok 6 - force == mass * acceleration
</pre>
<p>The later gives you some idea of what failed. It also makes it easier to find the test in your script, simply search for &quot;simple exponential&quot;.</p>
<p>All test functions take a name argument. It's optional, but highly suggested that you use it.</p> <h3>I'm ok, you're not ok.</h3>
<p>The basic purpose of this module is to print out either &quot;ok #&quot; or &quot;not ok #&quot; depending on if a given test succeeded or failed. Everything else is just gravy.</p>
<p>All of the following print &quot;ok&quot; or &quot;not ok&quot; depending on if the test succeeded or failed. They all also return true or false, respectively.</p>
<dl> 
<dt><b>ok</b></dt> 
<dd> <pre>  ok($got eq $expected, $test_name);
    </pre> <p>This simply evaluates any expression (&quot;$got eq $expected&quot; is just a simple example) and uses that to determine if the test succeeded or failed. A true expression passes, a false one fails. Very simple.</p> <p>For example:</p>  <pre>    ok( $exp{9} == 81,                   'simple exponential' );
    ok( Film-&gt;can('db_Main'),            'set_db()' );
    ok( $p-&gt;tests == 4,                  'saw tests' );
    ok( !grep(!defined $_, @items),      'all items defined' );
    </pre> <p>(Mnemonic: &quot;This is ok.&quot;)</p> <p>$test_name is a very short description of the test that will be printed out. It makes it very easy to find a test in your script when it fails and gives others an idea of your intentions. $test_name is optional, but we <b>very</b> strongly encourage its use.</p> <p>Should an ok() fail, it will produce some diagnostics:</p>  <pre>    not ok 18 - sufficient mucus
    #   Failed test 'sufficient mucus'
    #   in foo.t at line 42.
    </pre> <p>This is the same as Test::Simple's ok() routine.</p> </dd> 
<dt><b>is</b></dt> 
 
<dt><b>isnt</b></dt> 
<dd> <pre>  is  ( $got, $expected, $test_name );
  isnt( $got, $expected, $test_name );
    </pre> <p>Similar to ok(), is() and isnt() compare their two arguments with &quot;eq&quot; and &quot;ne&quot; respectively and use the result of that to determine if the test succeeded or failed. So these:</p>  <pre>    # Is the ultimate answer 42?
    is( ultimate_answer(), 42,          &quot;Meaning of Life&quot; );
    # $foo isn't empty
    isnt( $foo, '',     &quot;Got some foo&quot; );
    </pre> <p>are similar to these:</p>  <pre>    ok( ultimate_answer() eq 42,        &quot;Meaning of Life&quot; );
    ok( $foo ne '',     &quot;Got some foo&quot; );
    </pre> <p>&quot;undef&quot; will only ever match &quot;undef&quot;. So you can test a value against &quot;undef&quot; like this:</p>  <pre>    is($not_defined, undef, &quot;undefined as expected&quot;);
    </pre> <p>(Mnemonic: &quot;This is that.&quot; &quot;This isn't that.&quot;)</p> <p>So why use these? They produce better diagnostics on failure. ok() cannot know what you are testing for (beyond the name), but is() and isnt() know what the test was and why it failed. For example this test:</p>  <pre>    my $foo = 'waffle';  my $bar = 'yarblokos';
    is( $foo, $bar,   'Is foo the same as bar?' );
    </pre> <p>Will produce something like this:</p>  <pre>    not ok 17 - Is foo the same as bar?
    #   Failed test 'Is foo the same as bar?'
    #   in foo.t at line 139.
    #          got: 'waffle'
    #     expected: 'yarblokos'
    </pre> <p>So you can figure out what went wrong without rerunning the test.</p> <p>You are encouraged to use is() and isnt() over ok() where possible, however do not be tempted to use them to find out if something is true or false!</p>  <pre>  # XXX BAD!
  is( exists $brooklyn{tree}, 1, 'A tree grows in Brooklyn' );
    </pre> <p>This does not check if &quot;exists $brooklyn{tree}&quot; is true, it checks if it returns 1. Very different. Similar caveats exist for false and 0. In these cases, use ok().</p>  <pre>  ok( exists $brooklyn{tree},    'A tree grows in Brooklyn' );
    </pre> <p>A simple call to isnt() usually does not provide a strong test but there are cases when you cannot say much more about a value than that it is different from some other value:</p>  <pre>  new_ok $obj, &quot;Foo&quot;;
  my $clone = $obj-&gt;clone;
  isa_ok $obj, &quot;Foo&quot;, &quot;Foo-&gt;clone&quot;;
  isnt $obj, $clone, &quot;clone() produces a different object&quot;;
    </pre> <p>Historically we supported an &quot;isn't()&quot; function as an alias of isnt(), however in Perl 5.37.9 support for the use of apostrophe as a package separator was deprecated and by Perl 5.42.0 support for it will have been removed completely. Accordingly use of &quot;isn't()&quot; is also deprecated, and will produce warnings when used unless 'deprecated' warnings are specifically disabled in the scope where it is used. You are strongly advised to migrate to using isnt() instead.</p> </dd> 
<dt><b>like</b></dt> 
<dd> <pre>  like( $got, qr/expected/, $test_name );
    </pre> <p>Similar to ok(), like() matches $got against the regex &quot;qr/expected/&quot;.</p> <p>So this:</p>  <pre>    like($got, qr/expected/, 'this is like that');
    </pre> <p>is similar to:</p>  <pre>    ok( $got =~ m/expected/, 'this is like that');
    </pre> <p>(Mnemonic &quot;This is like that&quot;.)</p> <p>The second argument is a regular expression. It may be given as a regex reference (i.e. &quot;qr//&quot;) or (for better compatibility with older perls) as a string that looks like a regex (alternative delimiters are currently not supported):</p>  <pre>    like( $got, '/expected/', 'this is like that' );
    </pre> <p>Regex options may be placed on the end ('/expected/i').</p> <p>Its advantages over ok() are similar to that of is() and isnt(). Better diagnostics on failure.</p> </dd> 
<dt><b>unlike</b></dt> 
<dd> <pre>  unlike( $got, qr/expected/, $test_name );
    </pre> <p>Works exactly as like(), only it checks if $got <b>does not</b> match the given pattern.</p> </dd> 
<dt><b>cmp_ok</b></dt> 
<dd> <pre>  cmp_ok( $got, $op, $expected, $test_name );
    </pre> <p>Halfway between ok() and is() lies cmp_ok(). This allows you to compare two arguments using any binary perl operator. The test passes if the comparison is true and fails otherwise.</p>  <pre>    # ok( $got eq $expected );
    cmp_ok( $got, 'eq', $expected, 'this eq that' );
    # ok( $got == $expected );
    cmp_ok( $got, '==', $expected, 'this == that' );
    # ok( $got &amp;&amp; $expected );
    cmp_ok( $got, '&amp;&amp;', $expected, 'this &amp;&amp; that' );
    ...etc...
    </pre> <p>Its advantage over ok() is when the test fails you'll know what $got and $expected were:</p>  <pre>    not ok 1
    #   Failed test in foo.t at line 12.
    #     '23'
    #         &amp;&amp;
    #     undef
    </pre> <p>It's also useful in those cases where you are comparing numbers and is()'s use of &quot;eq&quot; will interfere:</p>  <pre>    cmp_ok( $big_hairy_number, '==', $another_big_hairy_number );
    </pre> <p>It's especially useful when comparing greater-than or smaller-than relation between values:</p>  <pre>    cmp_ok( $some_value, '&lt;=', $upper_limit );
    </pre> </dd> 
<dt><b>can_ok</b></dt> 
<dd> <pre>  can_ok($module, @methods);
  can_ok($object, @methods);
    </pre> <p>Checks to make sure the $module or $object can do these @methods (works with functions, too).</p>  <pre>    can_ok('Foo', qw(this that whatever));
    </pre> <p>is almost exactly like saying:</p>  <pre>    ok( Foo-&gt;can('this') &amp;&amp; 
        Foo-&gt;can('that') &amp;&amp; 
        Foo-&gt;can('whatever') 
      );
    </pre> <p>only without all the typing and with a better interface. Handy for quickly testing an interface.</p> <p>No matter how many @methods you check, a single can_ok() call counts as one test. If you desire otherwise, use:</p>  <pre>    foreach my $meth (@methods) {
        can_ok('Foo', $meth);
    }
    </pre> </dd> 
<dt><b>isa_ok</b></dt> 
<dd> <pre>  isa_ok($object,   $class, $object_name);
  isa_ok($subclass, $class, $object_name);
  isa_ok($ref,      $type,  $ref_name);
    </pre> <p>Checks to see if the given &quot;$object-&gt;isa($class)&quot;. Also checks to make sure the object was defined in the first place. Handy for this sort of thing:</p>  <pre>    my $obj = Some::Module-&gt;new;
    isa_ok( $obj, 'Some::Module' );
    </pre> <p>where you'd otherwise have to write</p>  <pre>    my $obj = Some::Module-&gt;new;
    ok( defined $obj &amp;&amp; $obj-&gt;isa('Some::Module') );
    </pre> <p>to safeguard against your test script blowing up.</p> <p>You can also test a class, to make sure that it has the right ancestor:</p>  <pre>    isa_ok( 'Vole', 'Rodent' );
    </pre> <p>It works on references, too:</p>  <pre>    isa_ok( $array_ref, 'ARRAY' );
    </pre> <p>The diagnostics of this test normally just refer to 'the object'. If you'd like them to be more specific, you can supply an $object_name (for example 'Test customer').</p> </dd> 
<dt><b>new_ok</b></dt> 
<dd> <pre>  my $obj = new_ok( $class );
  my $obj = new_ok( $class =&gt; \@args );
  my $obj = new_ok( $class =&gt; \@args, $object_name );
    </pre> <p>A convenience function which combines creating an object and calling isa_ok() on that object.</p> <p>It is basically equivalent to:</p>  <pre>    my $obj = $class-&gt;new(@args);
    isa_ok $obj, $class, $object_name;
    </pre> <p>If @args is not given, an empty list will be used.</p> <p>This function only works on new() and it assumes new() will return just a single object which isa $class.</p> </dd> 
<dt><b>subtest</b></dt> 
<dd> <pre>    subtest $name =&gt; \&amp;code, @args;
    </pre> <p>subtest() runs the &amp;code as its own little test with its own plan and its own result. The main test counts this as a single test using the result of the whole subtest to determine if its ok or not ok.</p> <p>For example...</p>  <pre>  use Test::More tests =&gt; 3;
 
  pass(&quot;First test&quot;);
  subtest 'An example subtest' =&gt; sub {
      plan tests =&gt; 2;
      pass(&quot;This is a subtest&quot;);
      pass(&quot;So is this&quot;);
  };
  pass(&quot;Third test&quot;);
    </pre> <p>This would produce.</p>  <pre>  1..3
  ok 1 - First test
      # Subtest: An example subtest
      1..2
      ok 1 - This is a subtest
      ok 2 - So is this
  ok 2 - An example subtest
  ok 3 - Third test
    </pre> <p>A subtest may call &quot;skip_all&quot;. No tests will be run, but the subtest is considered a skip.</p>  <pre>  subtest 'skippy' =&gt; sub {
      plan skip_all =&gt; 'cuz I said so';
      pass('this test will never be run');
  };
    </pre> <p>Returns true if the subtest passed, false otherwise.</p> <p>Due to how subtests work, you may omit a plan if you desire. This adds an implicit done_testing() to the end of your subtest. The following two subtests are equivalent:</p>  <pre>  subtest 'subtest with implicit done_testing()', sub {
      ok 1, 'subtests with an implicit done testing should work';
      ok 1, '... and support more than one test';
      ok 1, '... no matter how many tests are run';
  };
  subtest 'subtest with explicit done_testing()', sub {
      ok 1, 'subtests with an explicit done testing should work';
      ok 1, '... and support more than one test';
      ok 1, '... no matter how many tests are run';
      done_testing();
  };
    </pre> <p>Extra arguments given to &quot;subtest&quot; are passed to the callback. For example:</p>  <pre>    sub my_subtest {
        my $range = shift;
        ...
    }
    for my $range (1, 10, 100, 1000) {
        subtest &quot;testing range $range&quot;, \&amp;my_subtest, $range;
    }
    </pre> </dd> 
<dt><b>pass</b></dt> 
 
<dt><b>fail</b></dt> 
<dd> <pre>  pass($test_name);
  fail($test_name);
    </pre> <p>Sometimes you just want to say that the tests have passed. Usually the case is you've got some complicated condition that is difficult to wedge into an ok(). In this case, you can simply use pass() (to declare the test ok) or fail (for not ok). They are synonyms for ok(1) and ok(0).</p> <p>Use these very, very, very sparingly.</p> </dd>
</dl> <h3>Module tests</h3>
<p>Sometimes you want to test if a module, or a list of modules, can successfully load. For example, you'll often want a first test which simply loads all the modules in the distribution to make sure they work before going on to do more complicated testing.</p>
<p>For such purposes we have &quot;use_ok&quot; and &quot;require_ok&quot;.</p>
<dl> 
<dt><b>require_ok</b></dt> 
<dd> <pre>   require_ok($module);
   require_ok($file);
    </pre> <p>Tries to &quot;require&quot; the given $module or $file. If it loads successfully, the test will pass. Otherwise it fails and displays the load error.</p> <p>&quot;require_ok&quot; will guess whether the input is a module name or a filename.</p> <p>No exception will be thrown if the load fails.</p>  <pre>    # require Some::Module
    require_ok &quot;Some::Module&quot;;
    # require &quot;Some/File.pl&quot;;
    require_ok &quot;Some/File.pl&quot;;
    # stop testing if any of your modules will not load
    for my $module (@module) {
        require_ok $module or BAIL_OUT &quot;Can't load $module&quot;;
    }
    </pre> </dd> 
<dt><b>use_ok</b></dt> 
<dd> <pre>   BEGIN { use_ok($module); }
   BEGIN { use_ok($module, @imports); }
    </pre> <p>Like &quot;require_ok&quot;, but it will &quot;use&quot; the $module in question and only loads modules, not files.</p> <p>If you just want to test a module can be loaded, use &quot;require_ok&quot;.</p> <p>If you just want to load a module in a test, we recommend simply using &quot;use&quot; directly. It will cause the test to stop.</p> <p>It's recommended that you run use_ok() inside a BEGIN block so its functions are exported at compile-time and prototypes are properly honored.</p> <p>If @imports are given, they are passed through to the use. So this:</p>  <pre>   BEGIN { use_ok('Some::Module', qw(foo bar)) }
    </pre> <p>is like doing this:</p>  <pre>   use Some::Module qw(foo bar);
    </pre> <p>Version numbers can be checked like so:</p>  <pre>   # Just like &quot;use Some::Module 1.02&quot;
   BEGIN { use_ok('Some::Module', 1.02) }
    </pre> <p>Don't try to do this:</p>  <pre>   BEGIN {
       use_ok('Some::Module');
       ...some code that depends on the use...
       ...happening at compile time...
   }
    </pre> <p>because the notion of &quot;compile-time&quot; is relative. Instead, you want:</p>  <pre>  BEGIN { use_ok('Some::Module') }
  BEGIN { ...some code that depends on the use... }
    </pre> <p>If you want the equivalent of &quot;use Foo ()&quot;, use a module but not import anything, use &quot;require_ok&quot;.</p>  <pre>  BEGIN { require_ok &quot;Foo&quot; }
    </pre> </dd>
</dl> <h3>Complex data structures</h3>
<p>Not everything is a simple eq check or regex. There are times you need to see if two data structures are equivalent. For these instances Test::More provides a handful of useful functions.</p>
<p><b>NOTE</b> I'm not quite sure what will happen with filehandles.</p>
<dl> 
<dt><b>is_deeply</b></dt> 
<dd> <pre>  is_deeply( $got, $expected, $test_name );
    </pre> <p>Similar to is(), except that if $got and $expected are references, it does a deep comparison walking each data structure to see if they are equivalent. If the two structures are different, it will display the place where they start differing.</p> <p>is_deeply() compares the dereferenced values of references, the references themselves (except for their type) are ignored. This means aspects such as blessing and ties are not considered &quot;different&quot;.</p> <p>is_deeply() currently has very limited handling of function reference and globs. It merely checks if they have the same referent. This may improve in the future.</p> <p>Test::Differences and Test::Deep provide more in-depth functionality along these lines.</p> <p><b>NOTE</b> <b>is_deeply()</b> has limitations when it comes to comparing strings and refs:</p>  <pre>    my $path = path('.');
    my $hash = {};
    is_deeply( $path, &quot;$path&quot; ); # ok
    is_deeply( $hash, &quot;$hash&quot; ); # fail
    </pre> <p>This happens because is_deeply will unoverload all arguments unconditionally. It is probably best not to use is_deeply with overloading. For legacy reasons this is not likely to ever be fixed. If you would like a much better tool for this you should see Test2::Suite Specifically Test2::Tools::Compare has an is() function that works like &quot;is_deeply&quot; with many improvements.</p> </dd>
</dl> <h3>Diagnostics</h3>
<p>If you pick the right test function, you'll usually get a good idea of what went wrong when it failed. But sometimes it doesn't work out that way. So here we have ways for you to write your own diagnostic messages which are safer than just &quot;print STDERR&quot;.</p>
<dl> 
<dt><b>diag</b></dt> 
<dd> <pre>  diag(@diagnostic_message);
    </pre> <p>Prints a diagnostic message which is guaranteed not to interfere with test output. Like &quot;print&quot; @diagnostic_message is simply concatenated together.</p> <p>Returns false, so as to preserve failure.</p> <p>Handy for this sort of thing:</p>  <pre>    ok( grep(/foo/, @users), &quot;There's a foo user&quot; ) or
        diag(&quot;Since there's no foo, check that /etc/bar is set up right&quot;);
    </pre> <p>which would produce:</p>  <pre>    not ok 42 - There's a foo user
    #   Failed test 'There's a foo user'
    #   in foo.t at line 52.
    # Since there's no foo, check that /etc/bar is set up right.
    </pre> <p>You might remember &quot;ok() or diag()&quot; with the mnemonic open() or die().</p> <p><b>NOTE</b> The exact formatting of the diagnostic output is still changing, but it is guaranteed that whatever you throw at it won't interfere with the test.</p> </dd> 
<dt><b>note</b></dt> 
<dd> <pre>  note(@diagnostic_message);
    </pre> <p>Like diag(), except the message will not be seen when the test is run in a harness. It will only be visible in the verbose TAP stream.</p> <p>Handy for putting in notes which might be useful for debugging, but don't indicate a problem.</p>  <pre>    note(&quot;Tempfile is $tempfile&quot;);
    </pre> </dd> 
<dt><b>explain</b></dt> 
<dd> <pre>  my @dump = explain @diagnostic_message;
    </pre> <p>Will dump the contents of any references in a human readable format. Usually you want to pass this into &quot;note&quot; or &quot;diag&quot;.</p> <p>Handy for things like...</p>  <pre>    is_deeply($have, $want) || diag explain $have;
    </pre> <p>or</p>  <pre>    note explain \%args;
    Some::Class-&gt;method(%args);
    </pre> </dd>
</dl> <h3>Conditional tests</h3>
<p>Sometimes running a test under certain conditions will cause the test script to die. A certain function or method isn't implemented (such as fork() on MacOS), some resource isn't available (like a net connection) or a module isn't available. In these cases it's necessary to skip tests, or declare that they are supposed to fail but will work in the future (a todo test).</p>
<p>For more details on the mechanics of skip and todo tests see Test::Harness.</p>
<p>The way Test::More handles this is with a named block. Basically, a block of tests which can be skipped over or made todo. It's best if I just show you...</p>
<dl> 
<dt><b>SKIP: BLOCK</b></dt> 
<dd> <pre>  SKIP: {
      skip $why, $how_many if $condition;
      ...normal testing code goes here...
  }
    </pre> <p>This declares a block of tests that might be skipped, $how_many tests there are, $why and under what $condition to skip them. An example is the easiest way to illustrate:</p>  <pre>    SKIP: {
        eval { require HTML::Lint };
        skip &quot;HTML::Lint not installed&quot;, 2 if $@;
        my $lint = new HTML::Lint;
        isa_ok( $lint, &quot;HTML::Lint&quot; );
        $lint-&gt;parse( $html );
        is( $lint-&gt;errors, 0, &quot;No errors found in HTML&quot; );
    }
    </pre> <p>If the user does not have HTML::Lint installed, the whole block of code <i>won't be run at all</i>. Test::More will output special ok's which Test::Harness interprets as skipped, but passing, tests.</p> <p>It's important that $how_many accurately reflects the number of tests in the SKIP block so the # of tests run will match up with your plan. If your plan is &quot;no_plan&quot; $how_many is optional and will default to 1.</p> <p>It's perfectly safe to nest SKIP blocks. Each SKIP block must have the label &quot;SKIP&quot;, or Test::More can't work its magic.</p> <p>You don't skip tests which are failing because there's a bug in your program, or for which you don't yet have code written. For that you use TODO. Read on.</p> </dd> 
<dt><b>TODO: BLOCK</b></dt> 
<dd> <pre>    TODO: {
        local $TODO = $why if $condition;
        ...normal testing code goes here...
    }
    </pre> <p>Declares a block of tests you expect to fail and $why. Perhaps it's because you haven't fixed a bug or haven't finished a new feature:</p>  <pre>    TODO: {
        local $TODO = &quot;URI::Geller not finished&quot;;
        my $card = &quot;Eight of clubs&quot;;
        is( URI::Geller-&gt;your_card, $card, 'Is THIS your card?' );
        my $spoon;
        URI::Geller-&gt;bend_spoon;
        is( $spoon, 'bent',    &quot;Spoon bending, that's original&quot; );
    }
    </pre> <p>With a todo block, the tests inside are expected to fail. Test::More will run the tests normally, but print out special flags indicating they are &quot;todo&quot;. Test::Harness will interpret failures as being ok. Should anything succeed, it will report it as an unexpected success. You then know the thing you had todo is done and can remove the TODO flag.</p> <p>The nice part about todo tests, as opposed to simply commenting out a block of tests, is that it is like having a programmatic todo list. You know how much work is left to be done, you're aware of what bugs there are, and you'll know immediately when they're fixed.</p> <p>Once a todo test starts succeeding, simply move it outside the block. When the block is empty, delete it.</p> <p>Note that, if you leave $TODO unset or undef, Test::More reports failures as normal. This can be useful to mark the tests as expected to fail only in certain conditions, e.g.:</p>  <pre>    TODO: {
        local $TODO = &quot;$^O doesn't work yet. :(&quot; if !_os_is_supported($^O);
        ...
    }
    </pre> </dd> 
<dt><b>todo_skip</b></dt> 
<dd> <pre>    TODO: {
        todo_skip $why, $how_many if $condition;
        ...normal testing code...
    }
    </pre> <p>With todo tests, it's best to have the tests actually run. That way you'll know when they start passing. Sometimes this isn't possible. Often a failing test will cause the whole program to die or hang, even inside an &quot;eval BLOCK&quot; with and using &quot;alarm&quot;. In these extreme cases you have no choice but to skip over the broken tests entirely.</p> <p>The syntax and behavior is similar to a &quot;SKIP: BLOCK&quot; except the tests will be marked as failing but todo. Test::Harness will interpret them as passing.</p> </dd> 
<dt>When do I use SKIP vs. TODO?</dt> 
<dd><b>If it's something the user might not be able to do</b>, use SKIP. This includes optional modules that aren't installed, running under an OS that doesn't have some feature (like fork() or symlinks), or maybe you need an Internet connection and one isn't available. <p><b>If it's something the programmer hasn't done yet</b>, use TODO. This is for any code you haven't written yet, or bugs you have yet to fix, but want to put tests in your testing script (always a good idea).</p> </dd>
</dl> <h3>Test control</h3>
<dl> 
<dt><b>BAIL_OUT</b></dt> 
<dd> <pre>    BAIL_OUT($reason);
    </pre> <p>Indicates to the harness that things are going so badly all testing should terminate. This includes the running of any additional test scripts.</p> <p>This is typically used when testing cannot continue such as a critical module failing to compile or a necessary external utility not being available such as a database connection failing.</p> <p>The test will exit with 255.</p> <p>For even better control look at Test::Most.</p> </dd>
</dl> <h3>Discouraged comparison functions</h3>
<p>The use of the following functions is discouraged as they are not actually testing functions and produce no diagnostics to help figure out what went wrong. They were written before is_deeply() existed because I couldn't figure out how to display a useful diff of two arbitrary data structures.</p>
<p>These functions are usually used inside an ok().</p>

<pre>    ok( eq_array(\@got, \@expected) );
</pre>
<p>is_deeply() can do that better and with diagnostics.</p>

<pre>    is_deeply( \@got, \@expected );
</pre>
<p>They may be deprecated in future versions.</p>
<dl> 
<dt><b>eq_array</b></dt> 
<dd> <pre>  my $is_eq = eq_array(\@got, \@expected);
    </pre> <p>Checks if two arrays are equivalent. This is a deep check, so multi-level structures are handled correctly.</p> </dd> 
<dt><b>eq_hash</b></dt> 
<dd> <pre>  my $is_eq = eq_hash(\%got, \%expected);
    </pre> <p>Determines if the two hashes contain the same keys and values. This is a deep check.</p> </dd> 
<dt><b>eq_set</b></dt> 
<dd> <pre>  my $is_eq = eq_set(\@got, \@expected);
    </pre> <p>Similar to eq_array(), except the order of the elements is <b>not</b> important. This is a deep check, but the irrelevancy of order only applies to the top level.</p>  <pre>    ok( eq_set(\@got, \@expected) );
    </pre> <p>Is better written:</p>  <pre>    is_deeply( [sort @got], [sort @expected] );
    </pre> <p><b>NOTE</b> By historical accident, this is not a true set comparison. While the order of elements does not matter, duplicate elements do.</p> <p><b>NOTE</b> eq_set() does not know how to deal with references at the top level. The following is an example of a comparison which might not work:</p>  <pre>    eq_set([\1, \2], [\2, \1]);
    </pre> <p>Test::Deep contains much better set comparison functions.</p> </dd>
</dl> <h3>Extending and Embedding Test::More</h3>
<p>Sometimes the Test::More interface isn't quite enough. Fortunately, Test::More is built on top of Test::Builder which provides a single, unified backend for any test library to use. This means two test libraries which both use Test::Builder <b>can</b> be used together in the same program.</p>
<p>If you simply want to do a little tweaking of how the tests behave, you can access the underlying Test::Builder object like so:</p>
<dl> 
<dt><b>builder</b></dt> 
<dd> <pre>    my $test_builder = Test::More-&gt;builder;
    </pre> <p>Returns the Test::Builder object underlying Test::More for you to play with.</p> </dd>
</dl> <h2>EXIT CODES</h2>
<p>If all your tests passed, Test::Builder will exit with zero (which is normal). If anything failed it will exit with how many failed. If you run less (or more) tests than you planned, the missing (or extras) will be considered failures. If no tests were ever run Test::Builder will throw a warning and exit with 255. If the test died, even after having successfully completed all its tests, it will still be considered a failure and will exit with 255.</p>
<p>So the exit codes are...</p>

<pre>    0                   all tests successful
    255                 test died or all passed but wrong # of tests run
    any other number    how many failed (including missing or extras)
</pre>
<p>If you fail more than 254 tests, it will be reported as 254.</p>
<p><b>NOTE</b> This behavior may go away in future versions.</p> <h2>COMPATIBILITY</h2>
<p>Test::More works with Perls as old as 5.8.1.</p>
<p>Thread support is not very reliable before 5.10.1, but that's because threads are not very reliable before 5.10.1.</p>
<p>Although Test::More has been a core module in versions of Perl since 5.6.2, Test::More has evolved since then, and not all of the features you're used to will be present in the shipped version of Test::More. If you are writing a module, don't forget to indicate in your package metadata the minimum version of Test::More that you require. For instance, if you want to use done_testing() but want your test script to run on Perl 5.10.0, you will need to explicitly require Test::More &gt; 0.88.</p>
<p>Key feature milestones include:</p>
<dl> 
<dt>subtests</dt> 
<dd>Subtests were released in Test::More 0.94, which came with Perl 5.12.0. Subtests did not implicitly call done_testing() until 0.96; the first Perl with that fix was Perl 5.14.0 with 0.98.</dd> 
<dt>done_testing()</dt> 
<dd>This was released in Test::More 0.88 and first shipped with Perl in 5.10.1 as part of Test::More 0.92.</dd> 
<dt>cmp_ok()</dt> 
<dd>Although cmp_ok() was introduced in 0.40, 0.86 fixed an important bug to make it safe for overloaded objects; the fixed first shipped with Perl in 5.10.1 as part of Test::More 0.92.</dd> 
<dt>new_ok() note() and explain()</dt> 
<dd>These were was released in Test::More 0.82, and first shipped with Perl in 5.10.1 as part of Test::More 0.92.</dd>
</dl>
<p>There is a full version history in the Changes file, and the Test::More versions included as core can be found using Module::CoreList:</p>

<pre>    $ corelist -a Test::More
</pre> <h2>CAVEATS and NOTES</h2>
<dl> 
<dt>UTF-8 / &quot;Wide character in print&quot;</dt> 
<dd>If you use UTF-8 or other non-ASCII characters with Test::More you might get a &quot;Wide character in print&quot; warning. Using &quot;binmode STDOUT, &quot;:utf8&quot;&quot; will not fix it. Test::Builder (which powers Test::More) duplicates STDOUT and STDERR. So any changes to them, including changing their output disciplines, will not be seen by Test::More. <p>One work around is to apply encodings to STDOUT and STDERR as early as possible and before Test::More (or any other Test module) loads.</p>  <pre>    use open ':std', ':encoding(UTF-8)';
    use Test::More;
    </pre> <p>A more direct work around is to change the filehandles used by Test::Builder.</p>  <pre>    my $builder = Test::More-&gt;builder;
    binmode $builder-&gt;output,         &quot;:encoding(UTF-8)&quot;;
    binmode $builder-&gt;failure_output, &quot;:encoding(UTF-8)&quot;;
    binmode $builder-&gt;todo_output,    &quot;:encoding(UTF-8)&quot;;
    </pre> </dd> 
<dt>Overloaded objects</dt> 
<dd>String overloaded objects are compared <b>as strings</b> (or in cmp_ok()'s case, strings or numbers as appropriate to the comparison op). This prevents Test::More from piercing an object's interface allowing better blackbox testing. So if a function starts returning overloaded objects instead of bare strings your tests won't notice the difference. This is good. <p>However, it does mean that functions like is_deeply() cannot be used to test the internals of string overloaded objects. In this case I would suggest Test::Deep which contains more flexible testing functions for complex data structures.</p> </dd> 
<dt>Threads</dt> 
<dd>Test::More will only be aware of threads if &quot;use threads&quot; has been done <i>before</i> Test::More is loaded. This is ok:  <pre>    use threads;
    use Test::More;
    </pre> <p>This may cause problems:</p>  <pre>    use Test::More
    use threads;
    </pre> <p>5.8.1 and above are supported. Anything below that has too many bugs.</p> </dd>
</dl> <h2>HISTORY</h2>
<p>This is a case of convergent evolution with Joshua Pritikin's Test module. I was largely unaware of its existence when I'd first written my own ok() routines. This module exists because I can't figure out how to easily wedge test names into Test's interface (along with a few other problems).</p>
<p>The goal here is to have a testing utility that's simple to learn, quick to use and difficult to trip yourself up with while still providing more flexibility than the existing Test.pm. As such, the names of the most common routines are kept tiny, special cases and magic side-effects are kept to a minimum. WYSIWYG.</p> <h2>SEE ALSO</h2> <h3></h3> <h3>ALTERNATIVES</h3>
<p>Test2::Suite is the most recent and modern set of tools for testing.</p>
<p>Test::Simple if all this confuses you and you just want to write some tests. You can upgrade to Test::More later (it's forward compatible).</p>
<p>Test::Legacy tests written with Test.pm, the original testing module, do not play well with other testing libraries. Test::Legacy emulates the Test.pm interface and does play well with others.</p> <h3>ADDITIONAL LIBRARIES</h3>
<p>Test::Differences for more ways to test complex data structures. And it plays well with Test::More.</p>
<p>Test::Class is like xUnit but more perlish.</p>
<p>Test::Deep gives you more powerful complex data structure testing.</p>
<p>Test::Inline shows the idea of embedded testing.</p>
<p>Mock::Quick The ultimate mocking library. Easily spawn objects defined on the fly. Can also override, block, or reimplement packages as needed.</p>
<p>Test::FixtureBuilder Quickly define fixture data for unit tests.</p> <h3>OTHER COMPONENTS</h3>
<p>Test::Harness is the test runner and output interpreter for Perl. It's the thing that powers &quot;make test&quot; and where the &quot;prove&quot; utility comes from.</p> <h3>BUNDLES</h3>
<p>Test::Most Most commonly needed test functions and features.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>See Test2::Env for a list of meaningul environment variables.</p> <h2>AUTHORS</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt; with much inspiration from Joshua Pritikin's Test module and lots of help from Barrie Slaymaker, Tony Bowden, blackstar.co.uk, chromatic, Fergal Daly and the perl-qa gang.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>BUGS</h2>
<p>See &lt;https://github.com/Test-More/test-more/issues&gt; to report and view bugs.</p> <h2>SOURCE</h2>
<p>The source code repository for Test::More can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2008 by Michael G Schwern &lt;schwern@pobox.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
