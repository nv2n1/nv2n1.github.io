---
title: "Test::BDD::Cucumber::Manual::Steps(3)"
name: "test-bdd-cucumber-manual-steps"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-manual-steps/"
description: "Test::BDD::Cucumber::Manual::Steps – How to write Step Definitions"
---

<p>Test::BDD::Cucumber::Manual::Steps – How to write Step Definitions</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>INTRODUCTION</h2>
<p>The 'code' part of a Cucumber test-suite are the Step Definition files which match steps, and execute code based on them. This document aims to give you a quick overview of those.</p> <h2>STARTING OFF</h2>
<p>Most of your step files will want to start something like:</p>

<pre> #!perl
 package my_step_functions_for_feature_X;
 use strict;
 use warnings;
 use Test::More; # 'use Test2::V0;' is also supported
 use Test::BDD::Cucumber::StepFile;
</pre>
<p>The fake shebang line gives some hints to syntax highlighters, and &quot;use strict;&quot; and &quot;use warnings;&quot; are hopefully fairly standard at this point.</p>
<p>Most of <i>my</i> Step Definition files make use of Test::More, but you can use any Test2 or Test::Builder based testing module. E.g. &quot;Test2::V0&quot; or &quot;Test::Exception&quot;.</p>
<p>Test::BDD::Cucumber::StepFile gives us the functions Given(), When(), Then() and Step().</p> <h2>STEP DEFINITIONS</h2>
<pre> Given qr/I have (\d+)/, sub {
    S-&gt;{'count'} += $1;
 };
 When &quot;The count is an integer&quot;, sub {
    S-&gt;{'count'} =
        int( S-&gt;{'count'} );
 };
 Then qr/The count should be (\d+)/, sub {
    is( S-&gt;{'count'}, C-&gt;matches-&gt;[0], &quot;Count matches&quot; );
 };
</pre>
<p>Each of the exported verb functions accept a regular expression (or a string that's used as one), and a coderef. The coderef is passed a single argument, the Test::BDD::Cucumber::StepContext object. Before the subref is executed, localized definitions of &quot;S&quot; and &quot;C&quot; are set, such that the lines below are equivalent:</p>

<pre>  # Access the first match
  sub { my $context = shift; print $context-&gt;matches-&gt;[0] }
  sub { C-&gt;matches-&gt;[0] }
  # Set a value in the scenario-level stash
  sub { my $context = shift; my $stash = $context-&gt;stash-&gt;{'scenario'}; $stash-&gt;{'count'} = 1 }
  sub { S-&gt;{'count'} = 1 }
</pre>
<p>We will evaluate the regex immediately before we execute the coderef, so you can use $1, $2, $etc. Similarly you can access named matches using $+{match_name}.</p> <h3>Accessing step, scenario and feature properties</h3>
<p>Step functions have access to the various properties of the step, scenario and feature in which they're being used. This includes tags, line numbers, etc. E.g.:</p>

<pre>  # Examples of step properties
  C-&gt;step-&gt;line-&gt;number
  C-&gt;step-&gt;verb
  C-&gt;step-&gt;original_verb
  # Examples of scenario properties
  C-&gt;scenario-&gt;name
  C-&gt;scenario-&gt;tags
  # Examples of feature properties
  C-&gt;feature-&gt;name
  C-&gt;feature-&gt;tags
  C-&gt;feature-&gt;language
</pre>
<p>For a full review of available properties, see Test::BDD::Cucumber::Model::Step, Test::BDD::Cucumber::Model::Scenario and Test::BDD::Cucumber::Model::Feature respectively.</p> <h3>Re-using step definitions</h3>
<p>Sometimes you want to call one step from another step. You can do this via the <i>StepContext</i>, using the dispatch() method. For example:</p>

<pre>  Given qr/I have entered (\d+)/, sub {
        C-&gt;dispatch( 'Given', &quot;I have pressed $1&quot;);
        C-&gt;dispatch( 'Given', &quot;I have pressed enter&quot;, { some =&gt; 'data' } );
  };
</pre>
<p>For more on this topic, check the Redispatching section in the documentation for &quot;Test::BDD::Cucumber::StepContext&quot;.</p> <h2>LOCALIZATION</h2>
<p>Both feature files and step files can be written using non-english Gherkin keywords. A german feature file could look like the example below.</p>

<pre>  # language: de
  Funktionalität: Grundlegende Taschenrechnerfunktionen
    Um sicherzustellen, dass ich die Calculator-Klasse korrekt programmiert habe,
    möchte ich als Entwickler einige grundlegende Funktionen prüfen,
    damit ich beruhigt meine Calculator-Klasse verwenden kann.
    Szenario: Anzeige des ersten Tastendrucks
      Gegeben sei ein neues Objekt der Klasse Calculator
      Wenn ich 1 gedrückt habe
      Dann ist auf der Anzeige 1 zu sehen
</pre>
<p>To see which keywords (and sub names) to use, ask pherkin about a specific language:</p>

<pre> &gt; pherkin --i18n de
 | feature          | &quot;Funktionalität&quot;                             |
 | background       | &quot;Grundlage&quot;                                  |
 ...
 | given (code)     | &quot;Angenommen&quot;, &quot;Gegebensei&quot;, &quot;Gegebenseien&quot;   |
 | when (code)      | &quot;Wenn&quot;                                       |
 | then (code)      | &quot;Dann&quot;                                       |
</pre>
<p>The last three lines of this list show you which sub names to use in your step file as indicated by the '(code)' suffix. A corresponding step file specifying a step function for &quot;Wenn ich 1 gedrückt habe&quot;, could be:</p>

<pre>  #!perl
  use strict;
  use warnings;
  use utf8;    # Interpret accented German chars in regexes and identifiers properly
  use Test::More;
  use Test::BDD::Cucumber::StepFile;
  Wenn qr/^ich (.+) gedrückt habe/, sub {
      S-&gt;{'Calculator'}-&gt;press($_) for split( /(,| und) /, C-&gt;matches-&gt;[0] );
  };
</pre>
<p>For more extensive examples see <i>examples/i18n_de/</i> and <i>examples/i18n_es</i>.</p> <h2>ADDITIONAL STEPS</h2>
<p>Next to the steps that will be matched directly against feature file input, a number of additional step functions are supported:</p>
<ul> <li>&quot;Before&quot; and &quot;After&quot; <p>These steps create hooks into the evaluation process of feature files. E.g.</p>  <pre>   Before sub {  # Run before every scenario
      # ... scenario set up code
   };
   After sub {  # Run after every scenario
     # ... scenario tear down code
   };
    </pre> <p>For more extensive hook functionality, see Test::BDD::Cucumber::Extension.</p> </li> <li>&quot;Transform&quot; <p>The &quot;Transform&quot; step serves to map matched values or table rows from feature file (string) input to step input values. The step takes two arguments, same as the &quot;Given&quot;, &quot;When&quot; and &quot;Then&quot; steps: a regular expression and a code reference. E.g.</p>  <pre>   Transform qr/^(\d+)$/, sub {
      # transform matches of digit-only strings
      my $rv = $1;
      # ... do something with $rv
      return $rv;
   };
   Transform qr/^table:col1,col2$/, sub {
      # transform tables with 2 columns, named col1 and col2 respectively
      my ($step_context, $data) = @_;
      # ... transform data in $data
      return $data;
   };
    </pre> </li>
</ul> <h2>BEST PRACTICES</h2>
<p>When writing step files, it's a good idea to take a few things into account.</p>
<ul> <li>Declare a &quot;package&quot; at the top of your step file <p>By declaring a specific package (your own), you make sure not to step on internals of other modules. At the time of writing, the default package is &quot;Test::BDD::Cucumber::StepFile&quot;, which may lead to errors being reported in that package, even though they occur in your step file (which is confusing).</p> <p>The default package may change in the future and it will likely not be seeded with the content of the &quot;T::B::C::StepFile&quot; package.</p> </li> <li>Declare a different &quot;package&quot; per step file <p>By using different packages per step file (or group of step files), name spaces are isolated which reduces the risk of importing functions with the same name from different packages.</p> <p>An example where this will be the case is when some of your step files are written using &quot;Test::More&quot; and some others are written using &quot;Test2::Bundle::More&quot; -- both export a function &quot;ok&quot;, but with conflicting function prototypes.</p> </li> <li>Don't define functions in your step file <p>Especially step files provided by extensions. Step files may be loaded more than once, depending on the exact scenario in which &quot;App::pherkin&quot; is run. When the step files are being loaded multiple times, there won't be any impact on step definition, but any function definitions will cause 'function redefined' warnings.</p> </li>
</ul> <h2>NEXT STEPS</h2>
<p>How step files are loaded is discussed in Test::BDD::Cucumber::Manual::Architecture, but isn't of much interest. Of far more interest should be seeing what you have available in Test::BDD::Cucumber::StepContext...</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>
