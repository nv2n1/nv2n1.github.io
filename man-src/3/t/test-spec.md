---
title: "Test::Spec(3)"
name: "test-spec"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-spec/"
description: "Test::Spec – Write tests in a declarative specification style"
---

<p>Test::Spec – Write tests in a declarative specification style</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Spec; # automatically turns on strict and warnings
  describe "A date" =&gt; sub {
    my $date;
    describe "in a leap year" =&gt; sub {
      before each =&gt; sub {
        $date = DateTime-&gt;new(year =&gt; 2000, month =&gt; 2, day =&gt; 28);
      };
      it "should know that it is in a leap year" =&gt; sub {
        ok($date-&gt;is_leap_year);
      };
      it "should recognize Feb. 29" =&gt; sub {
        is($date-&gt;add(days =&gt; 1)-&gt;day, 29);
      };
    };
    describe "not in a leap year" =&gt; sub {
      before each =&gt; sub {
        $date = DateTime-&gt;new(year =&gt; 2001, month =&gt; 2, day =&gt; 28);
      };
      it "should know that it is NOT in a leap year" =&gt; sub {
        ok(!$date-&gt;is_leap_year);
      };
      it "should NOT recognize Feb. 29" =&gt; sub {
        is($date-&gt;add(days =&gt; 1)-&gt;day, 1);
      };
    };
  };
  runtests unless caller;
  # Generates the following output:
  # ok 1 - A date in a leap year should know that it is in a leap year
  # ok 2 - A date in a leap year should recognize Feb. 29
  # ok 3 - A date not in a leap year should know that it is NOT in a leap year
  # ok 4 - A date not in a leap year should NOT recognize Feb. 29
  # 1..4</code></pre><h2>DESCRIPTION</h2>
<p>This is a declarative specification-style testing system for behavior-driven development (BDD) in Perl. The tests (a.k.a. examples) are named with strings instead of subroutine names, so your fingers will suffer less fatigue from underscore-itis, with the side benefit that the test reports are more legible.</p>
<p>This module is inspired by and borrows heavily from RSpec &lt;http://rspec.info/documentation&gt;, a BDD tool for the Ruby programming language.</p> <h3>EXPORTS</h3>
<p>When given <b>no list</b> (i.e. &quot;use Test::Spec;&quot;), this class will export:</p>
<ul> <li>Spec definition functions <p>These are the functions you will use to define behaviors and run your specs: &quot;describe&quot;, &quot;it&quot;, &quot;they&quot;, &quot;before&quot;, &quot;after&quot;, &quot;runtests&quot;, &quot;share&quot;, &quot;shared_examples_for&quot;, &quot;it_should_behave_like&quot;, and &quot;spec_helper&quot;.</p> </li> <li>The stub/mock functions in Test::Spec::Mocks.</li> <li>Everything that Test::More normally exports <p>This includes &quot;ok&quot;, &quot;is&quot; and friends. You'll use these to assert correct behavior.</p> </li> <li>Everything that Test::Deep normally exports <p>More assertions including &quot;cmp_deeply&quot;.</p> </li> <li>Everything that &quot;Test::Trap&quot; normally exports <p>The &quot;trap()&quot; function, which let you test behaviors that call &quot;exit()&quot; and other hard things like that. &quot;A block eval on steroids.&quot;</p> </li>
</ul>
<p>If you specify an import list, only functions directly from &quot;Test::Spec&quot; (those documented below) are available.</p> <h3>FUNCTIONS</h3>
<dl> 
<dt>runtests</dt> 
 
<dt>runtests(@patterns)</dt> 
<dd>Runs all the examples whose descriptions match one of the (non case-sensitive) regular expressions in @patterns. If @patterns is not provided, runs <i>all</i> examples. The environment variable &quot;SPEC&quot; will be used as a default pattern if present. <p>If called as a function (i.e. <i>not</i> a method call with &quot;-&gt;&quot;), &quot;runtests&quot; will autodetect the package from which it is called and run that package's examples. A useful idiom is:</p>  <pre>  runtests unless caller;
    </pre> <p>which will run the examples when the file is loaded as a script (for example, by running it from the command line), but not when it is loaded as a module (with &quot;require&quot; or &quot;use&quot;).</p> </dd> 
<dt>describe DESCRIPTION =&gt; CODE</dt> 
 
<dt>describe CODE</dt> 
<dd>Defines a specification context under which examples and more descriptions can be defined. All examples <i>must</i> come inside a &quot;describe&quot; block.</dd>
</dl> <dl> 
<dt>&quot;describe&quot; blocks can be nested to DRY up your specs.</dt> 
<dd>For large specifications, &quot;describe&quot; blocks can save you a lot of duplication:  <pre>  describe &quot;A User object&quot; =&gt; sub {
    my $user;
    before sub {
      $user = User-&gt;new;
    };
    describe &quot;from a web form&quot; =&gt; sub {
      before sub {
        $user-&gt;init_from_tree({ username =&gt; &quot;bbill&quot;, ... });
      };
      it &quot;should read its attributes from the form&quot;;
      describe &quot;when saving&quot; =&gt; sub {
        it &quot;should require a unique username&quot;;
        it &quot;should require a password&quot;;
      };
    };
  };
    </pre> <p>The setup work done in each &quot;before&quot; block cascades from one level to the next, so you don't have to make a call to some initialization function manually in each test. It's done automatically based on context.</p> </dd> 
<dt>Using describe blocks improves legibility without requiring more typing.</dt> 
<dd>The name of the context will be included by default in the success/failure report generated by Test::Builder-based testing methods (e.g. Test::More's <b>ok()</b> function). For an example like this:  <pre>  describe &quot;An unladen swallow&quot; =&gt; sub {
    it &quot;has an airspeed of 11 meters per second&quot; =&gt; sub {
      is($swallow-&gt;airspeed, &quot;11m/s&quot;);
    };
  };
    </pre> <p>The output generated is:</p>  <pre>  ok 1 - An unladen swallow has an airspeed of 11 meters per second
    </pre> <p>Contrast this to the following test case to generate the same output:</p>  <pre>  sub unladen_swallow_airspeed : Test {
    is($swallow-&gt;airspeed, &quot;11m/s&quot;,
       &quot;An unladen swallow has an airspeed of 11 meters per second&quot;);
  }
    </pre> </dd>
</dl> <p>&quot;describe&quot; blocks execute in the order in which they are defined. Multiple &quot;describe&quot; blocks with the same name are allowed. They do not replace each other, rather subsequent &quot;describe&quot;s extend the existing one of the same name.</p> <dl> 
<dt>context</dt> 
<dd>An alias for &quot;describe()&quot;.</dd> 
<dt>xdescribe</dt> 
<dd>Specification contexts may be disabled by calling &quot;xdescribe&quot; instead of &quot;describe()&quot;. All examples inside an &quot;xdescribe&quot; are reported as &quot;# TODO (disabled)&quot;, which prevents Test::Harness/prove from counting them as failures.</dd> 
<dt>xcontext</dt> 
<dd>An alias for &quot;xdescribe()&quot;.</dd> 
<dt>it SPECIFICATION =&gt; CODE</dt> 
 
<dt>it CODE</dt> 
 
<dt>it TODO_SPECIFICATION</dt> 
<dd>Defines an example to be tested. Despite its awkward name, &quot;it&quot; allows a natural (in my opinion) way to describe expected behavior:  <pre>  describe &quot;A captive of Buffalo Bill&quot; =&gt; sub {
    it &quot;puts the lotion on its skin&quot; =&gt; sub {
      ...
    };
    it &quot;puts the lotion in the basket&quot;; # TODO
  };
    </pre> <p>If a code reference is not passed, the specification is assumed to be unimplemented and will be reported as &quot;TODO (unimplemented)&quot; in the test results (see &quot;todo_skip&quot; in Test::Builder. TODO tests report as skipped, not failed.</p> </dd> 
<dt>they SPECIFICATION =&gt; CODE</dt> 
 
<dt>they CODE</dt> 
 
<dt>they TODO_SPECIFICATION</dt> 
<dd>An alias for &quot;it&quot;. This is useful for describing behavior for groups of items, so the verb agrees with the noun:  <pre>  describe &quot;Captives of Buffalo Bill&quot; =&gt; sub {
    they &quot;put the lotion on their skin&quot; =&gt; sub {
      ...
    };
    they &quot;put the lotion in the basket&quot;; # TODO
  };
    </pre> </dd> 
<dt>xit/xthey</dt> 
<dd>Examples may be disabled by calling <b>xit()</b>/<b>xthey()</b> instead of <b>it()</b>/<b>they()</b>. These examples are reported as &quot;# TODO (disabled)&quot;, which prevents Test::Harness/prove from counting them as failures.</dd> 
<dt>before each =&gt; CODE</dt> 
 
<dt>before all =&gt; CODE</dt> 
 
<dt>before CODE</dt> 
<dd>Defines code to be run before tests in the current describe block are run. If &quot;each&quot; is specified, CODE will be re-executed for every test in the context. If &quot;all&quot; is specified, CODE will only be executed before the first test. <p>The default is &quot;each&quot;, due to this logic presented in RSpec's documentation:</p> <p><i>&quot;It is very tempting to use before(:all) and after(:all) for situations</i> <i>in which it is not appropriate. before(:all) shares some (not all) state</i> <i>across multiple examples. This means that the examples become bound</i> <i>together, which is an absolute no-no in testing. You should really only</i> <i>ever use before(:all) to set up things that are global collaborators but</i> <i>not the things that you are describing in the examples.</i></p> <p><i>The most common cases of abuse are database access and/or fixture setup.</i> <i>Every example that accesses the database should start with a clean</i> <i>slate, otherwise the examples become brittle and start to lose their</i> <i>value with false negatives and, worse, false positives.&quot;</i></p> <p>(&lt;http://rspec.info/documentation/before_and_after.html&gt;)</p> <p>There is no restriction on having multiple before blocks. They will run in sequence within their respective &quot;each&quot; or &quot;all&quot; groups. &quot;before &quot;all&quot;&quot; blocks run before &quot;before &quot;each&quot;&quot; blocks.</p> </dd> 
<dt>after each =&gt; CODE</dt> 
 
<dt>after all =&gt; CODE</dt> 
 
<dt>after CODE</dt> 
<dd>Like &quot;before&quot;, but backwards. Runs CODE after each or all tests, respectively. The default is &quot;each&quot;. <p>&quot;after &quot;all&quot;&quot; blocks run <i>after</i> &quot;after &quot;each&quot;&quot; blocks.</p> </dd> 
<dt>around CODE</dt> 
<dd>Defines code to be run around tests in the current describe block are run. This code must call &quot;yield&quot;..  <pre>  our $var = 0;
  describe &quot;Something&quot; =&gt; sub {
    around {
      local $var = 1;
      yield;
    };
    it &quot;should have localized var&quot; =&gt; sub {
      is $var, 1;
    };
  };
    </pre> <p>This CODE will run around each example.</p> </dd> 
<dt>yield</dt> 
<dd>Runs examples in context of &quot;around&quot; block.</dd> 
<dt>shared_examples_for DESCRIPTION =&gt; CODE</dt> 
<dd>Defines a group of examples that can later be included in &quot;describe&quot; blocks or other &quot;shared_examples_for&quot; blocks. See &quot;Shared example groups&quot;. <p>Example group names are <b>global</b>, but example groups can be defined at any level (i.e. they can be defined in the global context, or inside a &quot;describe&quot; block).</p>  <pre>  my $browser;
  shared_examples_for &quot;all browsers&quot; =&gt; sub {
    it &quot;should open a URL&quot; =&gt; sub { ok($browser-&gt;open(&quot;http://www.google.com/&quot;)) };
    ...
  };
  describe &quot;Firefox&quot; =&gt; sub {
    before all =&gt; sub { $browser = Firefox-&gt;new };
    it_should_behave_like &quot;all browsers&quot;;
    it &quot;should have firefox features&quot;;
  };
  describe &quot;Safari&quot; =&gt; sub {
    before all =&gt; sub { $browser = Safari-&gt;new };
    it_should_behave_like &quot;all browsers&quot;;
    it &quot;should have safari features&quot;;
  };
    </pre> </dd> 
<dt>it_should_behave_like DESCRIPTION</dt> 
<dd>Asserts that the thing currently being tested passes all the tests in the example group identified by DESCRIPTION (having previously been defined with a &quot;shared_examples_for&quot; block). In essence, this is like copying all the tests from the named &quot;shared_examples_for&quot; block into the current context. See &quot;Shared example groups&quot; and shared_examples_for.</dd> 
<dt>share %HASH</dt> 
<dd>Registers %HASH for sharing data between tests and example groups. This lets you share variables with code in different lexical scopes without resorting to using package (i.e. global) variables or jumping through other hoops to circumvent scope problems. <p>Every hash that is &quot;share&quot;d refers to the <b>same data</b>. Sharing a hash will make its existing contents inaccessible, because afterwards it contains the same data that all other shared hashes contain. The result is that you get a hash with global semantics but with lexical scope (assuming %HASH is a lexical variable).</p> <p>There are a few benefits of using &quot;share&quot; over using a &quot;regular&quot; global hash. First, you don't have to decide what package the hash will belong to, which is annoying when you have specs in several packages referencing the same shared examples. You also don't have to clutter your examples with colons for fully-qualified names. For example, at my company our specs go in the &quot;ICA::TestCase&quot; hierarchy, and &quot;$ICA::TestCase::Some::Package::variable&quot; is exhausting to both the eyes and the hands. Lastly, using &quot;share&quot; allows &quot;Test::Spec&quot; to provide this functionality without deciding on the variable name for you (and thereby potentially clobbering one of your variables).</p>  <pre>  share %vars;      # %vars now refers to the global share
  share my %vars;   # declare and share %vars in one step
    </pre> </dd> 
<dt>spec_helper FILESPEC</dt> 
<dd>Loads the Perl source in &quot;FILESPEC&quot; into the current spec's package. If &quot;FILESPEC&quot; is relative (no leading slash), it is treated as relative to the spec file (i.e. <b>not</b> the currently running script). This lets you keep helper scripts near the specs they are used by without exercising your File::Spec skills in your specs.  <pre>  # in foo/spec.t
  spec_helper &quot;helper.pl&quot;;          # loads foo/helper.pl
  spec_helper &quot;helpers/helper.pl&quot;;  # loads foo/helpers/helper.pl
  spec_helper &quot;/path/to/helper.pl&quot;; # loads /path/to/helper.pl
    </pre> </dd>
</dl> <h3>Shared example groups</h3>
<p>This feature comes straight out of RSpec, as does this documentation:</p>
<p>You can create shared example groups and include those groups into other groups.</p>
<p>Suppose you have some behavior that applies to all editions of your product, both large and small.</p>
<p>First, factor out the &quot;shared&quot; behavior:</p>

<pre>  shared_examples_for &quot;all editions&quot; =&gt; sub {
    it &quot;should behave like all editions&quot; =&gt; sub {
      ...
    };
  };
</pre>
<p>then when you need to define the behavior for the Large and Small editions, reference the shared behavior using the &quot;it_should_behave_like()&quot; function.</p>

<pre>  describe &quot;SmallEdition&quot; =&gt; sub {
    it_should_behave_like &quot;all editions&quot;;
  };
  describe &quot;LargeEdition&quot; =&gt; sub {
    it_should_behave_like &quot;all editions&quot;;
    it &quot;should also behave like a large edition&quot; =&gt; sub {
      ...
    };
  };
</pre>
<p>&quot;it_should_behave_like&quot; will search for an example group by its description string, in this case, &quot;all editions&quot;.</p>
<p>Shared example groups may be included in other shared groups:</p>

<pre>  shared_examples_for &quot;All Employees&quot; =&gt; sub {
    it &quot;should be payable&quot; =&gt; sub {
      ...
    };
  };
  shared_examples_for &quot;All Managers&quot; =&gt; sub {
    it_should_behave_like &quot;All Employees&quot;;
    it &quot;should be bonusable&quot; =&gt; sub {
      ...
    };
  };
  describe Officer =&gt; sub {
    it_should_behave_like &quot;All Managers&quot;;
    it &quot;should be optionable&quot;;
  };
  # generates:
  ok 1 - Officer should be optionable
  ok 2 - Officer should be bonusable
  ok 3 - Officer should be payable
</pre>
<p><i>Refactoring into files</i></p>
<p>If you want to factor specs into separate files, variable scopes can be tricky. This is especially true if you follow the recommended pattern and give each spec its own package name. &quot;Test::Spec&quot; offers a couple of functions that ease this process considerably: share and spec_helper.</p>
<p>Consider the browsers example from &quot;shared_examples_for&quot;. A real browser specification would be large, so putting the specs for all browsers in the same file would be a bad idea. So let's say we create &quot;all_browsers.pl&quot; for the shared examples, and give Safari and Firefox &quot;safari.t&quot; and &quot;firefox.t&quot;, respectively.</p>
<p>The problem then becomes: how does the code in &quot;all_browsers.pl&quot; access the $browser variable? In the example code, $browser is a lexical variable that is in scope for all the examples. But once those examples are split into multiple files, you would have to use either package global variables or worse, come up with some other hack. This is where &quot;share&quot; and &quot;spec_helper&quot; come in.</p>

<pre>  # safari.t
  package Testcase::Safari;
  use Test::Spec;
  spec_helper 'all_browsers.pl';
  describe &quot;Safari&quot; =&gt; sub {
    share my %vars;
    before all =&gt; sub { $vars{browser} = Safari-&gt;new };
    it_should_behave_like &quot;all browsers&quot;;
    it &quot;should have safari features&quot;;
  };
  # firefox.t
  package Testcase::Firefox;
  use Test::Spec;
  spec_helper 'all_browsers.pl';
  describe &quot;Firefox&quot; =&gt; sub {
    share my %vars;
    before all =&gt; sub { $vars{browser} = Firefox-&gt;new };
    it_should_behave_like &quot;all browsers&quot;;
    it &quot;should have firefox features&quot;;
  };
  # in all_browsers.pl
  shared_examples_for &quot;all browsers&quot; =&gt; sub {
    # doesn't have to be the same name!
    share my %t;
    it &quot;should open a URL&quot; =&gt; sub {
      ok $t{browser}-&gt;open(&quot;http://www.google.com/&quot;);
    };
    ...
  };
</pre> <h3>Order of execution</h3>
<p>This example, shamelessly adapted from the RSpec website, gives an overview of the order in which examples run, with particular attention to &quot;before&quot; and &quot;after&quot;.</p>

<pre>  describe Thing =&gt; sub {
    before all =&gt; sub {
      # This is run once and only once, before all of the examples
      # and before any before(&quot;each&quot;) blocks.
    };
    before each =&gt; sub {
      # This is run before each example.
    };
    before sub {
      # &quot;each&quot; is the default, so this is the same as before(&quot;each&quot;)
    };
    it &quot;should do stuff&quot; =&gt; sub {
      ...
    };
    it &quot;should do more stuff&quot; =&gt; sub {
      ...
    };
    after each =&gt; sub {
      # this is run after each example
    };
    after sub {
      # &quot;each&quot; is the default, so this is the same as after(&quot;each&quot;)
    };
    after all =&gt; sub {
      # this is run once and only once after all of the examples
      # and after any after(&quot;each&quot;) blocks
    };
  };
</pre> <h2>SEE ALSO</h2>
<p>RSpec &lt;http://rspec.info&gt;, Test::More, Test::Deep, Test::Trap, Test::Builder.</p>
<p>The mocking and stubbing tools are in Test::Spec::Mocks.</p> <h2>AUTHOR</h2>
<p>Philip Garrett &lt;philip.garrett@icainformatics.com&gt;</p> <h2>CONTRIBUTING</h2>
<p>The source code for Test::Spec lives on github &lt;https://github.com/kingpong/perl-Test-Spec&gt;</p>
<p>If you want to contribute a patch, fork my repository, make your change, and send me a pull request.</p> <h2>SUPPORT</h2>
<p>If you have found a defect or have a feature request please report an issue at https://github.com/kingpong/perl-Test-Spec/issues. For help using the module, standard Perl support channels like Stack Overflow &lt;http://stackoverflow.com/&gt; and comp.lang.perl.misc &lt;http://groups.google.com/group/comp.lang.perl.misc&gt; are probably your best bet.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2010-2011 by Informatics Corporation of America.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
