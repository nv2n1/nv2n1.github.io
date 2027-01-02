---
title: "Test::SQL::Translator(3)"
name: "test-sql-translator"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-sql-translator/"
description: "Test::SQL::Translator – Test::More test functions for the Schema objects."
---

<p>Test::SQL::Translator – Test::More test functions for the Schema objects.</p> <h2>SYNOPSIS</h2>
<pre><code> # t/magic.t
 use FindBin '$Bin';
 use Test::More;
 use Test::SQL::Translator;
 # Run parse
 my $sqlt = SQL::Translator-&gt;new(
     parser =&gt; "Magic",
     filename =&gt; "$Bin/data/magic/test.magic",
     ...
 );
 ...
 my $schema = $sqlt-&gt;schema;
 # Test the table it produced.
 table_ok( $schema-&gt;get_table("Customer"), {
     name =&gt; "Customer",
     fields =&gt; [
         {
             name =&gt; "CustomerID",
             data_type =&gt; "INT",
             size =&gt; 12,
             default_value =&gt; undef,
             is_nullable =&gt; 0,
             is_primary_key =&gt; 1,
         },
         {
             name =&gt; "bar",
             data_type =&gt; "VARCHAR",
             size =&gt; 255,
             is_nullable =&gt; 0,
         },
     ],
     constraints =&gt; [
         {
             type =&gt; "PRIMARY KEY",
             fields =&gt; "CustomerID",
         },
     ],
     indices =&gt; [
         {
             name =&gt; "barindex",
             fields =&gt; ["bar"],
         },
     ],
 });</code></pre><h2>DESCRIPTION</h2>
<p>Provides a set of Test::More tests for Schema objects. Testing a parsed schema is then as easy as writing a perl data structure describing how you expect the schema to look. Also provides &quot;maybe_plan&quot; for conditionally running tests based on their dependencies.</p>
<p>The data structures given to the test subs don't have to include all the possible values, only the ones you expect to have changed. Any left out will be tested to make sure they are still at their default value. This is a useful check that you your parser hasn't accidentally set schema values you didn't expect it to.</p>
<p>For an example of the output run the <i>t/16xml-parser.t</i> test.</p> <h2>Tests</h2>
<p>All the tests take a first arg of the schema object to test, followed by a hash ref describing how you expect that object to look (you only need give the attributes you expect to have changed from the default). The 3rd arg is an optional test name to prepend to all the generated test names.</p> <h3>table_ok</h3> <h3>field_ok</h3> <h3>constraint_ok</h3> <h3>index_ok</h3> <h3>view_ok</h3> <h3>trigger_ok</h3> <h3>procedure_ok</h3> <h2>CONDITIONAL TESTS</h2>
<p>The &quot;maybe_plan&quot; function handles conditionally running an individual test. It is here to enable running the test suite even when dependencies are missing; not having (for example) GraphViz installed should not keep the test suite from passing.</p>
<p>&quot;maybe_plan&quot; takes the number of tests to (maybe) run, and a list of modules on which test execution depends:</p>

<pre>    maybe_plan(180, 'SQL::Translator::Parser::MySQL');
</pre>
<p>If one of &quot;SQL::Translator::Parser::MySQL&quot;'s dependencies does not exist, then the test will be skipped.</p>
<p>Instead of a number of tests, you can pass &quot;undef&quot; if you're using done_testing(), or 'no_plan' if you don't want a plan at all.</p> <h2>EXPORTS</h2>
<p>table_ok, field_ok, constraint_ok, index_ok, view_ok, trigger_ok, procedure_ok, maybe_plan</p> <h2>TODO</h2>
<dl> 
<dt>Test the tests!</dt> 
 
<dt>Test Count Constants</dt> 
<dd>Constants to give the number of tests each *_ok sub uses. e.g. How many tests does &quot;field_ok&quot; run? Can then use these to set up the test plan easily.</dd> 
<dt>Test skipping</dt> 
<dd>As the test subs wrap up lots of tests in one call you can't skip individual tests only whole sets e.g. a whole table or field. We could add &quot;skip_*&quot; items to the test hashes to allow per test skips. e.g.  <pre> skip_is_primary_key =&gt; &quot;Need to fix primary key parsing.&quot;,
    </pre> </dd> 
<dt>yaml test specs</dt> 
<dd>Maybe have the test subs also accept yaml for the test hash ref as it is much nicer for writing big data structures. We can then define tests as in input schema file and test yaml file to compare it against.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mark D. Addison &lt;mark.addison@itn.co.uk&gt;, Darren Chamberlain &lt;darren@cpan.org&gt;.</p>
<p>Thanks to Ken Y. Clark for the original table and field test code taken from his mysql test.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), SQL::Translator, SQL::Translator::Schema, Test::More.</p>
