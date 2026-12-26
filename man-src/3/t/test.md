---
title: "test(3)"
name: "test"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test/"
description: "Test – provides a simple framework for writing test scripts"
---

<p>Test – provides a simple framework for writing test scripts</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use Test;
  # use a BEGIN block so we print our plan before MyModule is loaded
  BEGIN { plan tests =&gt; 14, todo =&gt; [3,4] }
  # load your module...
  use MyModule;
  # Helpful notes.  All note-lines must start with a "#".
  print "# I'm testing MyModule version $MyModule::VERSION\n";
  ok(0); # failure
  ok(1); # success
  ok(0); # ok, expected failure (see todo list, above)
  ok(1); # surprise success!
  ok(0,1);             # failure: '0' ne '1'
  ok('broke','fixed'); # failure: 'broke' ne 'fixed'
  ok('fixed','fixed'); # success: 'fixed' eq 'fixed'
  ok('fixed',qr/x/);   # success: 'fixed' =~ qr/x/
  ok(sub { 1+1 }, 2);  # success: '2' eq '2'
  ok(sub { 1+1 }, 3);  # failure: '2' ne '3'
  my @list = (0,0);
  ok @list, 3, "\@list=".join(',',@list);      #extra notes
  ok 'segmentation fault', '/(?i)success/';    #regex match
  skip(
    $^O =~ m/MSWin/ ? "Skip if MSWin" : 0,  # whether to skip
    $foo, $bar  # arguments just like for ok(...)
  );
  skip(
    $^O =~ m/MSWin/ ? 0 : "Skip unless MSWin",  # whether to skip
    $foo, $bar  # arguments just like for ok(...)
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module simplifies the task of writing test files for Perl modules, such that their output is in the format that Test::Harness expects to see.</p> <h2>QUICK START GUIDE</h2>
<p>To write a test for your new (and probably not even done) module, create a new file called <i>t/test.t</i> (in a new <i>t</i> directory). If you have multiple test files, to test the &quot;foo&quot;, &quot;bar&quot;, and &quot;baz&quot; feature sets, then feel free to call your files <i>t/foo.t</i>, <i>t/bar.t</i>, and <i>t/baz.t</i></p> <h3>Functions</h3>
<p>This module defines three public functions, plan(...), ok(...), and skip(...). By default, all three are exported by the &quot;use Test;&quot; statement.</p>
<dl> 
<dt>plan(...)</dt> 
<dd> <pre>     BEGIN { plan %theplan; }
    </pre> <p>This should be the first thing you call in your test script. It declares your testing plan, how many there will be, if any of them should be allowed to fail, and so on.</p> <p>Typical usage is just:</p>  <pre>     use Test;
     BEGIN { plan tests =&gt; 23 }
    </pre> <p>These are the things that you can put in the parameters to plan:</p> </dd>
</dl> <dl> 
<dt>&quot;tests =&gt; <i>number</i>&quot;</dt> 
<dd>The number of tests in your script. This means all <b>ok()</b> and <b>skip()</b> calls.</dd> 
<dt>&quot;todo =&gt; [<i>1,5,14</i>]&quot;</dt> 
<dd>A reference to a list of tests which are allowed to fail. See &quot;TODO TESTS&quot;.</dd> 
<dt>&quot;onfail =&gt; sub { ... }&quot;</dt> 
 
<dt>&quot;onfail =&gt; \&amp;some_sub&quot;</dt> 
<dd>A subroutine reference to be run at the end of the test script, if any of the tests fail. See &quot;ONFAIL&quot;.</dd>
</dl> <p>You must call plan(...) once and only once. You should call it in a &quot;BEGIN {...}&quot; block, like so:</p>

<pre>     BEGIN { plan tests =&gt; 23 }
</pre> <dl> 
<dt>ok(...)</dt> 
<dd> <pre>  ok(1 + 1 == 2);
  ok($have, $expect);
  ok($have, $expect, $diagnostics);
    </pre> <p>This function is the reason for &quot;Test&quot;'s existence. It's the basic function that handles printing &quot;&quot;ok&quot;&quot; or &quot;&quot;not ok&quot;&quot;, along with the current test number. (That's what &quot;Test::Harness&quot; wants to see.)</p> <p>In its most basic usage, ok(...) simply takes a single scalar expression. If its value is true, the test passes; if false, the test fails. Examples:</p>  <pre>    # Examples of ok(scalar)
    ok( 1 + 1 == 2 );           # ok if 1 + 1 == 2
    ok( $foo =~ /bar/ );        # ok if $foo contains 'bar'
    ok( baz($x + $y) eq 'Armondo' );    # ok if baz($x + $y) returns
                                        # 'Armondo'
    ok( @a == @b );             # ok if @a and @b are the same
                                # length
    </pre> <p>The expression is evaluated in scalar context. So the following will work:</p>  <pre>    ok( @stuff );                       # ok if @stuff has any
                                        # elements
    ok( !grep !defined $_, @stuff );    # ok if everything in @stuff
                                        # is defined.
    </pre> <p>A special case is if the expression is a subroutine reference (in either &quot;sub {...}&quot; syntax or &quot;\&amp;foo&quot; syntax). In that case, it is executed and its value (true or false) determines if the test passes or fails. For example,</p>  <pre>    ok( sub {   # See whether sleep works at least passably
      my $start_time = time;
      sleep 5;
      time() - $start_time  &gt;= 4
    });
    </pre> <p>In its two-argument form, &quot;ok(<i>arg1</i>, <i>arg2</i>)&quot; compares the two scalar values to see if they match. They match if both are undefined, or if <i>arg2</i> is a regex that matches <i>arg1</i>, or if they compare equal with &quot;eq&quot;.</p>  <pre>    # Example of ok(scalar, scalar)
    ok( &quot;this&quot;, &quot;that&quot; );               # not ok, 'this' ne 'that'
    ok( &quot;&quot;, undef );                    # not ok, &quot;&quot; is defined
    </pre> <p>The second argument is considered a regex if it is either a regex object or a string that looks like a regex. Regex objects are constructed with the qr// operator in recent versions of perl. A string is considered to look like a regex if its first and last characters are &quot;/&quot;, or if the first character is &quot;m&quot; and its second and last characters are both the same non-alphanumeric non-whitespace character. These regexp</p> <p>Regex examples:</p>  <pre>    ok( 'JaffO', '/Jaff/' );    # ok, 'JaffO' =~ /Jaff/
    ok( 'JaffO', 'm|Jaff|' );   # ok, 'JaffO' =~ m|Jaff|
    ok( 'JaffO', qr/Jaff/ );    # ok, 'JaffO' =~ qr/Jaff/;
    ok( 'JaffO', '/(?i)jaff/ ); # ok, 'JaffO' =~ /jaff/i;
    </pre> <p>If either (or both!) is a subroutine reference, it is run and used as the value for comparing. For example:</p>  <pre>    ok sub {
        open(OUT, '&gt;', 'x.dat') || die $!;
        print OUT &quot;\x{e000}&quot;;
        close OUT;
        my $bytecount = -s 'x.dat';
        unlink 'x.dat' or warn &quot;Can't unlink : $!&quot;;
        return $bytecount;
      },
      4
    ;
    </pre> <p>The above test passes two values to &quot;ok(arg1, arg2)&quot; -- the first a coderef, and the second is the number 4. Before &quot;ok&quot; compares them, it calls the coderef, and uses its return value as the real value of this parameter. Assuming that $bytecount returns 4, &quot;ok&quot; ends up testing &quot;4 eq 4&quot;. Since that's true, this test passes.</p> <p>Finally, you can append an optional third argument, in &quot;ok(<i>arg1</i>,<i>arg2</i>, <i>note</i>)&quot;, where <i>note</i> is a string value that will be printed if the test fails. This should be some useful information about the test, pertaining to why it failed, and/or a description of the test. For example:</p>  <pre>    ok( grep($_ eq 'something unique', @stuff), 1,
        &quot;Something that should be unique isn't!\n&quot;.
        '@stuff = '.join ', ', @stuff
      );
    </pre> <p>Unfortunately, a note cannot be used with the single argument style of ok(). That is, if you try &quot;ok(<i>arg1</i>, <i>note</i>)&quot;, then &quot;Test&quot; will interpret this as &quot;ok(<i>arg1</i>, <i>arg2</i>)&quot;, and probably end up testing &quot;<i>arg1</i> eq <i>arg2</i>&quot; -- and that's not what you want!</p> <p>All of the above special cases can occasionally cause some problems. See &quot;BUGS and CAVEATS&quot;.</p> </dd> 
<dt>&quot;skip(<i>skip_if_true</i>, <i>args...</i>)&quot;</dt> 
<dd>This is used for tests that under some conditions can be skipped. It's basically equivalent to:  <pre>  if( $skip_if_true ) {
    ok(1);
  } else {
    ok( args... );
  }
    </pre> <p>...except that the ok(1) emits not just &quot;&quot;ok <i>testnum</i>&quot;&quot; but actually &quot;&quot;ok <i>testnum</i> # <i>skip_if_true_value</i>&quot;&quot;.</p> <p>The arguments after the <i>skip_if_true</i> are what is fed to ok(...) if this test isn't skipped.</p> <p>Example usage:</p>  <pre>  my $if_MSWin =
    $^O =~ m/MSWin/ ? 'Skip if under MSWin' : '';
  # A test to be skipped if under MSWin (i.e., run except under
  # MSWin)
  skip($if_MSWin, thing($foo), thing($bar) );
    </pre> <p>Or, going the other way:</p>  <pre>  my $unless_MSWin =
    $^O =~ m/MSWin/ ? '' : 'Skip unless under MSWin';
  # A test to be skipped unless under MSWin (i.e., run only under
  # MSWin)
  skip($unless_MSWin, thing($foo), thing($bar) );
    </pre> <p>The tricky thing to remember is that the first parameter is true if you want to <i>skip</i> the test, not <i>run</i> it; and it also doubles as a note about why it's being skipped. So in the first codeblock above, read the code as &quot;skip if MSWin -- (otherwise) test whether thing($foo) is thing($bar)&quot; or for the second case, &quot;skip unless MSWin...&quot;.</p> <p>Also, when your <i>skip_if_reason</i> string is true, it really should (for backwards compatibility with older Test.pm versions) start with the string &quot;Skip&quot;, as shown in the above examples.</p> <p>Note that in the above cases, thing($foo) and thing($bar) <i>are</i> evaluated -- but as long as the &quot;skip_if_true&quot; is true, then we skip(...) just tosses out their value (i.e., not bothering to treat them like values to ok(...). But if you need to <i>not</i> eval the arguments when skipping the test, use this format:</p>  <pre>  skip( $unless_MSWin,
    sub {
      # This code returns true if the test passes.
      # (But it doesn't even get called if the test is skipped.)
      thing($foo) eq thing($bar)
    }
  );
    </pre> <p>or even this, which is basically equivalent:</p>  <pre>  skip( $unless_MSWin,
    sub { thing($foo) }, sub { thing($bar) }
  );
    </pre> <p>That is, both are like this:</p>  <pre>  if( $unless_MSWin ) {
    ok(1);  # but it actually appends &quot;# $unless_MSWin&quot;
            #  so that Test::Harness can tell it's a skip
  } else {
    # Not skipping, so actually call and evaluate...
    ok( sub { thing($foo) }, sub { thing($bar) } );
  }
    </pre> </dd>
</dl> <h2>TEST TYPES</h2>
<ul> <li>NORMAL TESTS <p>These tests are expected to succeed. Usually, most or all of your tests are in this category. If a normal test doesn't succeed, then that means that something is <i>wrong</i>.</p> </li> <li>SKIPPED TESTS <p>The skip(...) function is for tests that might or might not be possible to run, depending on the availability of platform-specific features. The first argument should evaluate to true (think &quot;yes, please skip&quot;) if the required feature is <i>not</i> available. After the first argument, skip(...) works exactly the same way as ok(...) does.</p> </li> <li>TODO TESTS <p>TODO tests are designed for maintaining an <b>executable TODO list</b>. These tests are <i>expected to fail.</i> If a TODO test does succeed, then the feature in question shouldn't be on the TODO list, now should it?</p> <p>Packages should NOT be released with succeeding TODO tests. As soon as a TODO test starts working, it should be promoted to a normal test, and the newly working feature should be documented in the release notes or in the change log.</p> </li>
</ul> <h2>ONFAIL</h2>
<pre>  BEGIN { plan test =&gt; 4, onfail =&gt; sub { warn &quot;CALL 911!&quot; } }
</pre>
<p>Although test failures should be enough, extra diagnostics can be triggered at the end of a test run. &quot;onfail&quot; is passed an array ref of hash refs that describe each test failure. Each hash will contain at least the following fields: &quot;package&quot;, &quot;repetition&quot;, and &quot;result&quot;. (You shouldn't rely on any other fields being present.) If the test had an expected value or a diagnostic (or &quot;note&quot;) string, these will also be included.</p>
<p>The <i>optional</i> &quot;onfail&quot; hook might be used simply to print out the version of your package and/or how to report problems. It might also be used to generate extremely sophisticated diagnostics for a particularly bizarre test failure. However it's not a panacea. Core dumps or other unrecoverable errors prevent the &quot;onfail&quot; hook from running. (It is run inside an &quot;END&quot; block.) Besides, &quot;onfail&quot; is probably over-kill in most cases. (Your test code should be simpler than the code it is testing, yes?)</p> <h2>BUGS and CAVEATS</h2>
<ul> <li>ok(...)'s special handing of strings which look like they might be regexes can also cause unexpected behavior. An innocent:  <pre>    ok( $fileglob, '/path/to/some/*stuff/' );
    </pre> <p>will fail, since Test.pm considers the second argument to be a regex! The best bet is to use the one-argument form:</p>  <pre>    ok( $fileglob eq '/path/to/some/*stuff/' );
    </pre> </li> <li>ok(...)'s use of string &quot;eq&quot; can sometimes cause odd problems when comparing numbers, especially if you're casting a string to a number:  <pre>    $foo = &quot;1.0&quot;;
    ok( $foo, 1 );      # not ok, &quot;1.0&quot; ne 1
    </pre> <p>Your best bet is to use the single argument form:</p>  <pre>    ok( $foo == 1 );    # ok &quot;1.0&quot; == 1
    </pre> </li> <li>As you may have inferred from the above documentation and examples, &quot;ok&quot;'s prototype is &quot;($;$$)&quot; (and, incidentally, &quot;skip&quot;'s is &quot;($;$$$)&quot;). This means, for example, that you can do &quot;ok @foo, @bar&quot; to compare the <i>size</i> of the two arrays. But don't be fooled into thinking that &quot;ok @foo, @bar&quot; means a comparison of the contents of two arrays -- you're comparing <i>just</i> the number of elements of each. It's so easy to make that mistake in reading &quot;ok @foo, @bar&quot; that you might want to be very explicit about it, and instead write ok scalar(@foo), scalar(@bar).</li> <li>This almost definitely doesn't do what you expect:  <pre>     ok $thingy-&gt;can('some_method');
    </pre> <p>Why? Because &quot;can&quot; returns a coderef to mean &quot;yes it can (and the method is this...)&quot;, and then &quot;ok&quot; sees a coderef and thinks you're passing a function that you want it to call and consider the truth of the result of! I.e., just like:</p>  <pre>     ok $thingy-&gt;can('some_method')-&gt;();
    </pre> <p>What you probably want instead is this:</p>  <pre>     ok $thingy-&gt;can('some_method') &amp;&amp; 1;
    </pre> <p>If the &quot;can&quot; returns false, then that is passed to &quot;ok&quot;. If it returns true, then the larger expression &quot;$thingy-&gt;can('some_method') &amp;&amp; 1&quot; returns 1, which &quot;ok&quot; sees as a simple signal of success, as you would expect.</p> </li> <li>The syntax for &quot;skip&quot; is about the only way it can be, but it's still quite confusing. Just start with the above examples and you'll be okay. <p>Moreover, users may expect this:</p>  <pre>  skip $unless_mswin, foo($bar), baz($quux);
    </pre> <p>to not evaluate foo($bar) and baz($quux) when the test is being skipped. But in reality, they <i>are</i> evaluated, but &quot;skip&quot; just won't bother comparing them if $unless_mswin is true.</p> <p>You could do this:</p>  <pre>  skip $unless_mswin, sub{foo($bar)}, sub{baz($quux)};
    </pre> <p>But that's not terribly pretty. You may find it simpler or clearer in the long run to just do things like this:</p>  <pre>  if( $^O =~ m/MSWin/ ) {
    print &quot;# Yay, we're under $^O\n&quot;;
    ok foo($bar), baz($quux);
    ok thing($whatever), baz($stuff);
    ok blorp($quux, $whatever);
    ok foo($barzbarz), thang($quux);
  } else {
    print &quot;# Feh, we're under $^O.  Watch me skip some tests...\n&quot;;
    for(1 .. 4) { skip &quot;Skip unless under MSWin&quot; }
  }
    </pre> <p>But be quite sure that &quot;ok&quot; is called exactly as many times in the first block as &quot;skip&quot; is called in the second block.</p> </li>
</ul> <h2>ENVIRONMENT</h2>
<p>If &quot;PERL_TEST_DIFF&quot; environment variable is set, it will be used as a command for comparing unexpected multiline results. If you have GNU diff installed, you might want to set &quot;PERL_TEST_DIFF&quot; to &quot;diff -u&quot;. If you don't have a suitable program, you might install the &quot;Text::Diff&quot; module and then set &quot;PERL_TEST_DIFF&quot; to be &quot;perl -MText::Diff -e 'print diff(@ARGV)'&quot;. If &quot;PERL_TEST_DIFF&quot; isn't set but the &quot;Algorithm::Diff&quot; module is available, then it will be used to show the differences in multiline results.</p> <h2>NOTE</h2>
<p>A past developer of this module once said that it was no longer being actively developed. However, rumors of its demise were greatly exaggerated. Feedback and suggestions are quite welcome.</p>
<p>Be aware that the main value of this module is its simplicity. Note that there are already more ambitious modules out there, such as Test::More and Test::Unit.</p>
<p>Some earlier versions of this module had docs with some confusing typos in the description of skip(...).</p> <h2>SEE ALSO</h2>
<p>Test::Harness</p>
<p>Test::Simple, Test::More, Devel::Cover</p>
<p>Test::Builder for building your own testing library.</p>
<p>Test::Unit is an interesting XUnit-style testing library.</p>
<p>Test::Inline lets you embed tests in code.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 1998-2000 Joshua Nathaniel Pritikin.</p>
<p>Copyright (c) 2001-2002 Michael G. Schwern.</p>
<p>Copyright (c) 2002-2004 Sean M. Burke.</p>
<p>Current maintainer: Jesse Vincent. &lt;jesse@bestpractical.com&gt;</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
