---
title: "Test::BDD::Cucumber::Manual::Tutorial(3)"
name: "test-bdd-cucumber-manual-tutorial"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-manual-tutorial/"
description: "Test::BDD::Cucumber::Manual::Tutorial – Quick Start Guide"
---

<p>Test::BDD::Cucumber::Manual::Tutorial – Quick Start Guide</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>Introduction</h2>
<p>In this article we're going to jump straight in to using Test::BDD::Cucumber to build some simple tests for Digest, a core Perl module which provides message digests.</p>
<p>We'll create a &quot;features/&quot; directory, and put our first test case in it, &quot;features/basic.feature&quot; in it. The contents of it are, in their entirity:</p>

<pre> Feature: Simple tests of Digest.pm
  As a developer planning to use Digest.pm
  I want to test the basic functionality of Digest.pm
  In order to have confidence in it
  Background:
    Given a usable Digest class
  Scenario: Check MD5
     This scenario verifies the MD5 hash object of Digest.pm
    Given a Digest MD5 object
    When I've added &quot;foo bar baz&quot; to the object
    And I've added &quot;bat ban shan&quot; to the object
    Then the hex output is &quot;bcb56b3dd4674d5d7459c95e4c8a41d5&quot;
    Then the base64 output is &quot;1B2M2Y8AsgTpgAmY7PhCfg&quot;
  Scenario: Check SHA-1
     This scenario verifies the SHA-1 hash object of Digest.pm
    Given a Digest SHA-1 object
    When I've added &quot;&lt;data&gt;&quot; to the object
    Then the hex output is &quot;&lt;output&gt;&quot;
    Examples:
      | data | output   |
      | foo  | 0beec7b5ea3f0fdbc95d0dd47f3c5bc275da8a33 |
      | bar  | 62cdb7020ff920e5aa642c3d4066950dd1f01f4d |
      | baz  | bbe960a25ea311d21d40669e93df2003ba9b90a2 |
  Scenario: MD5 longer data
      This scenario tests multi-line input in the MD5 hash object
    Given a Digest MD5 object
    When I've added the following to the object
      &quot;&quot;&quot;
      Here is a chunk of text that works a bit like a HereDoc. We'll split
      off indenting space from the lines in it up to the indentation of the
      first \&quot;\&quot;\&quot;
      &quot;&quot;&quot;
    Then the hex output is &quot;75ad9f578e43b863590fae52d5d19ce6&quot;
</pre>
<p>This is a complete test, and if you run pherkin against it, you will get sane output! It just doesn't do anything ... yet.</p>
<p>In the &quot;features/&quot; we'll add a &quot;step_definitions/&quot; directory, and add our first (and again, only) step definitions &quot;features/step_definitions/basic_steps.pl&quot; file in it:</p>

<pre> #!perl
 use strict;
 use warnings;
 use Test2::Bundle::More;
 use Test::BDD::Cucumber::StepFile;
 Given qr/a usable (\S+) class/, sub { eval &quot;use $1;&quot; };
 Given qr/a Digest (\S+) object/, sub {
    my $object = Digest-&gt;new($1);
    ok( $object, &quot;Object created&quot; );
    S-&gt;{'object'} = $object;
 };
 When qr/I've added &quot;(.+)&quot; to the object/, sub {
    S-&gt;{'object'}-&gt;add( $1 );
 };
 When &quot;I've added the following to the object&quot;, sub {
    S-&gt;{'object'}-&gt;add( C-&gt;data );
 };
 Then qr/the (.+) output is &quot;(.+)&quot;/, sub {
    my $method = {base64 =&gt; 'b64digest', 'hex' =&gt; 'hexdigest' }-&gt;{ $1 } ||
        do { fail(&quot;Unknown output type $1&quot;); return };
    is( S-&gt;{'object'}-&gt;$method, $2 );
 };
 # Note: There's no C&lt;done_testing;&gt; at the end of the step file. This is
 #       intentional.
</pre>
<p>When you run pherkin or the Test::Builder-based test which does the same thing (900_run_features.t &lt;https://github.com/pherkin/test-bdd-cucumber-perl/blob/master/t/900_run_features.t&gt;), we look for a &quot;features/&quot; directory, and search for step definitions files (matched by &quot;*_steps.pl&quot;) and feature files (matched by &quot;*.feature&quot;).</p>
<p>The step matchers (the code that starts with &quot;Given&quot;, &quot;When&quot; and &quot;Then&quot;) are all loaded, and then we execute the feature files one by one. Let's step through the feature file, and look at how it matches up to the step definitions file.</p> <h2>Name and conditions of satisfaction</h2>
<pre> Feature: Simple tests of Digest.pm
  As a developer planning to use Digest.pm
  I want to test the basic functionality of Digest.pm
  In order to have confidence in it
</pre>
<p>The first non-comment line of your feature file is a description of what you intend to do. You need to start the name itself with the string &quot;Feature:&quot;, and that should be the first line of your file, save comments (denoted by #).</p>
<p>Anything after that before the next new-line are your conditions of satisfaction. These aren't parsed, they're treated as human-readable text, and by convention, they're a user story &lt;http://en.wikipedia.org/wiki/User_story&gt;.</p> <h2>Background</h2>
<pre>  Background:
    Given a usable Digest class
</pre>
<p>Next up, we have the Background section. The Background is a special kind of Scenario that doesn't have an explicit name, and should occur only once in your feature file. Its steps are run before the steps of every other scenario - the harnesses distributed with this distro won't display the Background section separately, they'll just subsume the steps in to the other scenarios.</p>
<p>This is matched by:</p>

<pre> Given qr/a usable (\S+) class/, sub { use_ok( $1 ); };
</pre>
<p>Given() is a function exported by Test::BDD::Cucumber::StepFile that accepts two arguments: a regular expression (or a string when you don't need to do any smart matching) and a coderef.</p>
<p>If you're paying attention, you might notice that &quot;use_ok&quot; comes from Test::More. <b>Each step is run, from a</b> Test::Builder <b>perspective, as</b> <b>its own distinct test file</b>. This happens seamlessly, so you can use any Test::Builder-based testing tools in your step definitions without really worrying about it. There's some more detail in Test::BDD::Cucumber::Manual::Steps.</p> <h2>The First Scenario...</h2>
<pre>  Scenario: Check MD5
     This scenario verifies the MD5 hash object of Digest.pm
    Given a Digest MD5 object
    When I've added &quot;foo bar baz&quot; to the object
    And I've added &quot;bat ban shan&quot; to the object
    Then the hex output is &quot;bcb56b3dd4674d5d7459c95e4c8a41d5&quot;
    Then the base64 output is &quot;1B2M2Y8AsgTpgAmY7PhCfg&quot;
</pre>
<p>The first scenario is delimited from the previous steps by a blank line, and it's called <i>Check MD5</i>. Scenarios are marked out using the &quot;Scenario:&quot; keyword, and just like the Background section before, it's a series of steps.</p>
<p>Between the &quot;Scenario:&quot; line and the step lines, there's a description. Any line starting with one of the step keywords (&quot;Given&quot;, &quot;When&quot; or &quot;Then&quot;) is considered to terminate the description block (to start the group of step lines).</p>
<p>The steps rely on the step before, which means we can examine the Test::BDD::Cucumber::StepContext object $c a little more closely.</p>

<pre> Given qr/a Digest (\S+) object/, sub {
    my $c = shift;
    my $object = Digest-&gt;new($1);
    ok( $object, &quot;Object created&quot; );
    $c-&gt;stash-&gt;{'scenario'}-&gt;{'object'} = $object;
 };
</pre>
<p>Creates a step definition. We create a new Digest object, and then use Test::More's ok() function to check that worked. We then put it in the <i>stash</i> for other steps to use. There are three stashes documented in Test::BDD::Cucumber::StepContext, &quot;feature&quot;, &quot;scenario&quot; and &quot;step&quot;. As you might expect, &quot;feature&quot; is available to all step definitions that are being executed as part of a feature, and &quot;scenario&quot; is available to all steps that are being executed as part of a scenario.</p>
<p>The context is the single argument that gets passed to each step, and it contains evertything that step should need to execute. We'll be looking at some of the methods you can call against it as we look at other steps, and you can find complete documentation for it here: Test::BDD::Cucumber::StepContext.</p>
<p>You'll note that the code above differs from the very first example, where we made use of &quot;C&quot; and &quot;S&quot;. &quot;C&quot; is a function which returns the current context, and &quot;S&quot; is a function which returns the scenario stash. So the above can be written:</p>

<pre> Given qr/a Digest (\S+) object/, sub {
    my $object = Digest-&gt;new($1);
    ok( $object, &quot;Object created&quot; );
    S-&gt;{'object'} = $object;
 };
</pre>
<p>This scenario also introduce several ways of starting a step, <i>Given</i>, <i>When</i>, and <i>Then</i>, as well as <i>And</i>. These are used to organize steps by type, with <i>Given</i> tending to describe setup steps, <i>When</i> describing the key actions that you're testing, and <i>Then</i> describing the outputs you're looking for. You can find more on this here: &lt;https://github.com/cucumber/cucumber/wiki/Given-When-Then&gt;.</p>
<p>A step definition you've declared with <i>Given</i> <b>will not</b> match a step starting with <b>Then</b>. You can use the keyword <i>Step</i> to declare general matching steps in your step definition files, although it's considered bad practice.</p>
<p>Finally, the keywords <i>And</i> and <i>But</i> are simply replaced with the verb on the line before them.</p> <h2>Scenario Outlines</h2>
<pre>  Scenario: Check SHA-1
     This scenario verifies the SHA-1 hash object of Digest.pm
    Given a Digest SHA-1 object
    When I've added &quot;&lt;data&gt;&quot; to the object
    Then the hex output is &quot;&lt;output&gt;&quot;
    Examples:
      | data | output   |
      | foo  | 0beec7b5ea3f0fdbc95d0dd47f3c5bc275da8a33 |
      | bar  | 62cdb7020ff920e5aa642c3d4066950dd1f01f4d |
      | baz  | bbe960a25ea311d21d40669e93df2003ba9b90a2 |
</pre>
<p>The next scenario adds one of the three ways you can provide structured data to your steps, using placeholders and a table. This scenario is run three times, one for each table row, and with the &quot; &lt;placeholders&quot; &gt; being replaced by the appropriate row's column. These are called Scenario Outlines &lt;https://github.com/cucumber/cucumber/wiki/Scenario-outlines&gt;.</p>
<p>One scenario outline can have multiple &quot;Examples&quot;, e.g.</p>

<pre>  Scenario: Check SHA-1
     This scenario verifies the SHA-1 hash object of Digest.pm
    Given a Digest SHA-1 object
    When I've added &quot;&lt;data&gt;&quot; to the object
    Then the hex output is &quot;&lt;output&gt;&quot;
    Examples: 'foo' example
        This is the 'foo' examples
        description block.
      | data | output   |
      | foo  | 0beec7b5ea3f0fdbc95d0dd47f3c5bc275da8a33 |
    Examples: other examples
        This description block describes
        the other examples.
      | data | output   |
      | bar  | 62cdb7020ff920e5aa642c3d4066950dd1f01f4d |
      | baz  | bbe960a25ea311d21d40669e93df2003ba9b90a2 |
</pre> <h2>Multiline Step Arguments</h2>
<pre>  Scenario: MD5 longer data
      This scenario tests multi-line input in the MD5 hash object
    Given a Digest MD5 object
    When I've added the following to the object
      &quot;&quot;&quot;
      Here is a chunk of text that works a bit like a HereDoc. We'll split
      off indenting space from the lines in it up to the indentation of the
      first \&quot;\&quot;\&quot;
      &quot;&quot;&quot;
    Then the hex output is &quot;75ad9f578e43b863590fae52d5d19ce6&quot;
</pre>
<p>While before we were looking at structured data on a Scenario level, we can also provide it on a Step level, in two ways. Firstly, we can provide multi-line strings, as above, using a feature that is syntactically similar to &quot;pystring&quot;s, and conceptually similar to HEREDOCs. The contents of the string will be available to the step definition via the data() method of the <i>context</i>:</p>

<pre> When &quot;I've added the following to the object&quot;, sub {
    S-&gt;{'object'}-&gt;add( C-&gt;data );
 };
</pre>
<p>While we don't have an example of it here, you can also provide tables to your steps, which will also be available via data():</p>

<pre> Scenario: Sort Employees
   Given a set of employees
     | name  | wage   | hair color |
     | Peter | 10,000 | brown      |
     | John  | 20,000 | blond      |
     | Joan  | 30,000 | green      |
</pre>
<p>You can find out more about these features in the Cucumber documentation here: &lt;https://github.com/cucumber/cucumber/wiki/Multiline-Step-Arguments&gt;.</p> <h2>Conditional execution and tags</h2>
<p>There are times when only a subset of the scenarios in a feature should be run. To that end, &quot;pherkin&quot; (like &quot;cucumber&quot;) has a command line option to select the set of scenarios to be run, based on &quot;tags&quot;.</p>
<p>These tags can be inserted in a scenario before the &quot;Feature&quot; line, before the &quot;Scenario&quot; line and before the &quot;Examples&quot; line. Tags are cumulative: tags on a feature are applied to all scenarios and examples.</p>
<p>Here's the initial example from the tutorial with tags added.</p>

<pre> @feature-tag1 @feature-tag2
 Feature: Simple tests of Digest.pm
  As a developer planning to use Digest.pm
  I want to test the basic functionality of Digest.pm
  In order to have confidence in it
  Background:
    Given a usable Digest class
  @scenario-tag
  Scenario: Check SHA-1
     This scenario verifies the SHA-1 hash object of Digest.pm
    Given a Digest SHA-1 object
    When I've added &quot;&lt;data&gt;&quot; to the object
    Then the hex output is &quot;&lt;output&gt;&quot;
    @daily-tests-tag
    Examples: 'foo' example
        This is the 'foo' examples
        description block.
      | data | output   |
      | foo  | 0beec7b5ea3f0fdbc95d0dd47f3c5bc275da8a33 |
    @weekly-tests-tag
    Examples: other examples
        This description block describes
        the other examples.
      | data | output   |
      | bar  | 62cdb7020ff920e5aa642c3d4066950dd1f01f4d |
      | baz  | bbe960a25ea311d21d40669e93df2003ba9b90a2 |
</pre>
<p>In order to run all scenarios, except the weekly tests, run:</p>

<pre>  pherkin --tags=~@weekly-tests-tag
</pre>
<p>In order to run all scenarios marked with &quot;@feature-tag1&quot; except the weekly tests, run:</p>

<pre>  pherkin --tags=@feature-tag1 --tags=~@weekly-tests-tag
</pre>
<p>In order to run all scenarios marked with &quot;@feature-tag1&quot; as well as those marked with &quot;@feature-tag2&quot;, run:</p>

<pre>  pherkin --tags=@feature-tag1,@feature-tag2
</pre> <h2>Non-English features and step files</h2>
<p>By default, pherkin expects your features and step definitions to be written in English. Since feature files are mainly used for communication within your team, you might want to use your native language. To see a list of the languages you can used, ask pherkin what languages are supported:</p>

<pre> &gt; pherkin --i18n help
 | af        | Afrikaans           | Afrikaans         |
 | ar        | Arabic              | العربية           |
 | bg        | Bulgarian           | български         |
 | bm        | Malay               | Bahasa Melayu     |
 | ca        | Catalan             | català            |
 ...
</pre>
<p>To see which keywords (and sub names) to use, ask pherkin about a specific language:</p>

<pre> &gt; pherkin --i18n de
 | feature          | &quot;Funktionalität&quot;                             |
 | background       | &quot;Grundlage&quot;                                  |
 | scenario         | &quot;Szenario&quot;                                   |
 | scenarioOutline  | &quot;Szenariogrundriss&quot;                          |
 | examples         | &quot;Beispiele&quot;                                  |
 | given            | &quot;Angenommen&quot;, &quot;Gegeben sei&quot;, &quot;Gegeben seien&quot; |
 | when             | &quot;Wenn&quot;                                       |
 | then             | &quot;Dann&quot;                                       |
 | and              | &quot;Und&quot;                                        |
 | but              | &quot;Aber&quot;                                       |
 | given (code)     | &quot;Angenommen&quot;, &quot;Gegebensei&quot;, &quot;Gegebenseien&quot;   |
 | when (code)      | &quot;Wenn&quot;                                       |
 | then (code)      | &quot;Dann&quot;                                       |
</pre>
<p>The last three lines of this list show you which sub names to use in your step file. Head over to the <i>i18n</i> directory for some examples.</p> <h2>Next Steps...</h2>
<p>That's the tutorial done! You can find out more about writing steps in Test::BDD::Cucumber::Manual::Steps, the documentation for our simple command-line tool in App::pherkin, and how to integrate with Test::Builder in Test::BDD::Cucumber::Manual::Integration.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>
