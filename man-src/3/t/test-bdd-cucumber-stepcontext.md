---
title: "Test::BDD::Cucumber::StepContext(3)"
name: "test-bdd-cucumber-stepcontext"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-stepcontext/"
description: "Test::BDD::Cucumber::StepContext – Data made available to step definitions"
---

<p>Test::BDD::Cucumber::StepContext – Data made available to step definitions</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>The coderefs in Step Definitions have a single argument passed to them, a &quot;Test::BDD::Cucumber::StepContext&quot; object. This is an attribute-only class, populated by Test::BDD::Cucumber::Executor.</p>
<p>When steps are run normally, C() is set directly before execution to return the context; this allows you to do:</p>

<pre>  sub { return C-&gt;columns }
</pre>
<p>instead of:</p>

<pre>  sub { my $c = shift; return $c-&gt;columns; }
</pre> <h2>ATTRIBUTES</h2> <h3>columns</h3>
<p>If the step-specific data supplied is a table, the this attribute will contain the column names in the order they appeared.</p> <h3>_data</h3>
<p>Step-specific data. Will either be a text string in the case of a &quot;&quot;&quot; string, or an arrayref of hashrefs if the step had an associated table.</p>
<p>See the &quot;data&quot; method below.</p> <h3>stash</h3>
<p>A hash of hashes, containing two keys, &quot;feature&quot;, &quot;scenario&quot;. The stash allows you to persist data across features or scenarios.</p>
<p>The scenario-level stash is also available to steps by calling S(), making the following two lines of code equivalent:</p>

<pre> sub { my $context = shift; my $stash = $context-&gt;stash-&gt;{'scenario'}; $stash-&gt;{'count'} = 1 }
 sub { S-&gt;{'count'} = 1 }
</pre> <h3>feature</h3> <h3>scenario</h3> <h3>step</h3>
<p>Links to the Test::BDD::Cucumber::Model::Feature, Test::BDD::Cucumber::Model::Scenario, and Test::BDD::Cucumber::Model::Step objects respectively.</p> <h3>verb</h3>
<p>The lower-cased verb a Step Definition was called with.</p> <h3>text</h3>
<p>The text of the step, minus the verb. Placeholders will have already been multiplied out at this point.</p> <h3>harness</h3>
<p>The Test::BDD::Cucumber::Harness harness being used by the executor.</p> <h3>executor</h3>
<p>Weak reference to the Test::BDD::Cucumber::Executor being used - this allows for step redispatch.</p> <h3>matches</h3>
<p>Any matches caught by the Step Definition's regex. These are also available as $1, $2 etc as appropriate.</p> <h3>is_hook</h3>
<p>The harness processing the output can decide whether to shop information for this step which is actually an internal hook, i.e. a Before or After step</p> <h3>parent</h3>
<p>If a step redispatches to another step, the child step will have a link back to its parent step here; otherwise undef. See &quot;Redispatching&quot;.</p> <h2>METHODS</h2> <h3>background</h3>
<p>Boolean for &quot;is this step being run as part of the background section?&quot;. Currently implemented by asking the linked Scenario object...</p> <h3>data</h3>
<p>See the &quot;_data&quot; attribute above.</p>
<p>Calling this method will return either the &quot;&quot;&quot; string, or a possibly Transform-ed set of table data.</p> <h3>matches</h3>
<p>See the &quot;_matches&quot; attribute above.</p>
<p>Call this method will return the possibly Transform-ed matches .</p> <h3>transform</h3>
<p>Used internally to transform data and placeholders, but it can also be called from within your Given/When/Then code.</p> <h2>Redispatching</h2>
<p>Sometimes you want to call one step from another step. You can do this via the <i>StepContext</i>, using the dispatch() method. For example:</p>

<pre>  Given qr/I have entered (\d+)/, sub {
        C-&gt;dispatch( 'Given', &quot;I have pressed $1&quot;);
        C_&gt;dispatch( 'Given', &quot;I have passed-in data&quot;, C-&gt;data );
        C-&gt;dispatch( 'Given', &quot;I have pressed enter&quot;, { some =&gt; 'data' } );
  };
</pre>
<p>You redispatch step will have its own, new step context with almost everything copied from the parent step context. However, specifically not copied are: &quot;columns&quot;, &quot;data&quot;, the &quot;step&quot; object, and of course the &quot;verb&quot; and the &quot;text&quot;.</p>
<p>If you want to pass data to your child step, you should IDEALLY do it via the text of the step itself, or failing that, through the scenario-level stash. Otherwise it'd make more sense just to be calling some subroutine... But you <b>can</b> pass in a third argument - a hashref which will be used as &quot;data&quot;. The data in that third argument can be one of:</p>
<ul> <li>a string <p>This scenario corresponds with having a &quot;&quot;&quot; ... &quot;&quot;&quot; string argument to the step. It's passed to the child step verbatim.</p> </li> <li>a hash reference (deprecated) <p>This scenario corresponds with the third example above and has been supported historically. There is no good reason to use this type of argument passing, because there is no way for a feature to pass data to the step. When you need to use this scenario, please consider implementing a separate subroutine instead.</p> </li> <li>a reference to an array of hashes <p>This scenario corresponsds with a data table argument to the step. The names of the columns are taken from the first hash in the array (the first row in the data table).</p> <p>No transformations are applied to the table passed in to prevent duplicate transformations being applied.</p> </li>
</ul>
<p>The value of the third argument will be used as the &quot;C-&gt;data&quot; value for the &quot;StepContext&quot; of the child step. All values passed in, will be passed to the child without applying &quot;Transform&quot; declarations. That way, double transformation is prevented.</p>
<p>If the step you dispatch to doesn't pass for any reason (can't be found, dies, fails, whatever), it'll throw an exception. This will get caught by the parent step, which will then fail, and show debugging output.</p>
<p><b>You must use the English names for the step verb, because we have no access to</b> <b>the parser. Also, remember to quote them as if you're in a step file, there may</b> <b>be a subroutine defined with the same name.</b></p> <h3>dispatch</h3>
<pre>    C-&gt;dispatch( 'Then', &quot;the page has loaded successfully&quot;);
</pre>
<p>See the paragraphs immediately above this</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>
