---
title: "SQL::Abstract::Test(3)"
name: "sql-abstract-test"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-abstract-test/"
description: "SQL::Abstract::Test – Helper function for testing SQL::Abstract"
---

<p>SQL::Abstract::Test – Helper function for testing SQL::Abstract</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Abstract;
  use Test::More;
  use SQL::Abstract::Test import =&gt; [qw/
    is_same_sql_bind is_same_sql is_same_bind
    eq_sql_bind eq_sql eq_bind
  /];
  my ($sql, @bind) = SQL::Abstract-&gt;new-&gt;select(%args);
  is_same_sql_bind($given_sql,    \@given_bind,
                   $expected_sql, \@expected_bind, $test_msg);
  is_same_sql($given_sql, $expected_sql, $test_msg);
  is_same_bind(\@given_bind, \@expected_bind, $test_msg);
  my $is_same = eq_sql_bind($given_sql,    \@given_bind,
                            $expected_sql, \@expected_bind);
  my $sql_same = eq_sql($given_sql, $expected_sql);
  my $bind_same = eq_bind(\@given_bind, \@expected_bind);</code></pre><h2>DESCRIPTION</h2>
<p>This module is only intended for authors of tests on SQL::Abstract and related modules; it exports functions for comparing two SQL statements and their bound values.</p>
<p>The SQL comparison is performed on <i>abstract syntax</i>, ignoring differences in spaces or in levels of parentheses. Therefore the tests will pass as long as the semantics is preserved, even if the surface syntax has changed.</p>
<p><b>Disclaimer</b> : the semantic equivalence handling is pretty limited. A lot of effort goes into distinguishing significant from non-significant parenthesis, including AND/OR operator associativity. Currently this module does not support commutativity and more intelligent transformations like De Morgan's laws <br/> &lt;http://en.wikipedia.org/wiki/De_Morgan's_laws&gt;, etc.</p>
<p>For a good overview of what this test framework is currently capable of refer to &quot;t/10test.t&quot;</p> <h2>FUNCTIONS</h2> <h3>is_same_sql_bind</h3>
<pre>  is_same_sql_bind(
    $given_sql, \@given_bind,
    $expected_sql, \@expected_bind,
    $test_msg
  );
  is_same_sql_bind(
    \[$given_sql, @given_bind],
    \[$expected_sql, @expected_bind],
    $test_msg
  );
  is_same_sql_bind(
    $dbic_rs-&gt;as_query
    $expected_sql, \@expected_bind,
    $test_msg
  );
</pre>
<p>Compares given and expected pairs of &quot;($sql, \@bind)&quot; by unpacking @_ as shown in the examples above and passing the arguments to &quot;eq_sql&quot; and &quot;eq_bind&quot;. Calls &quot;ok&quot; in Test::Builder with the combined result, with $test_msg as message. If the test fails, a detailed diagnostic is printed.</p> <h3>is_same_sql</h3>
<pre>  is_same_sql(
    $given_sql,
    $expected_sql,
    $test_msg
  );
</pre>
<p>Compares given and expected SQL statements via &quot;eq_sql&quot;, and calls &quot;ok&quot; in Test::Builder on the result, with $test_msg as message. If the test fails, a detailed diagnostic is printed.</p> <h3>is_same_bind</h3>
<pre>  is_same_bind(
    \@given_bind,
    \@expected_bind,
    $test_msg
  );
</pre>
<p>Compares given and expected bind values via &quot;eq_bind&quot;, and calls &quot;ok&quot; in Test::Builder on the result, with $test_msg as message. If the test fails, a detailed diagnostic is printed.</p> <h3>eq_sql_bind</h3>
<pre>  my $is_same = eq_sql_bind(
    $given_sql, \@given_bind,
    $expected_sql, \@expected_bind,
  );
  my $is_same = eq_sql_bind(
    \[$given_sql, @given_bind],
    \[$expected_sql, @expected_bind],
  );
  my $is_same = eq_sql_bind(
    $dbic_rs-&gt;as_query
    $expected_sql, \@expected_bind,
  );
</pre>
<p>Unpacks @_ depending on the given arguments and calls &quot;eq_sql&quot; and &quot;eq_bind&quot;, returning their combined result.</p> <h3>eq_sql</h3>
<pre>  my $is_same = eq_sql($given_sql, $expected_sql);
</pre>
<p>Compares the abstract syntax of two SQL statements. Similar to &quot;is_same_sql&quot;, but it just returns a boolean value and does not print diagnostics or talk to Test::Builder. If the result is false, the global variable &quot;$sql_differ&quot; will contain the SQL portion where a difference was encountered; this is useful for printing diagnostics.</p> <h3>eq_bind</h3>
<pre>  my $is_same = eq_sql(\@given_bind, \@expected_bind);
</pre>
<p>Compares two lists of bind values, taking into account the fact that some of the values may be arrayrefs (see &quot;bindtype&quot; in SQL::Abstract). Similar to &quot;is_same_bind&quot;, but it just returns a boolean value and does not print diagnostics or talk to Test::Builder.</p> <h2>GLOBAL VARIABLES</h2> <h3>$case_sensitive</h3>
<p>If true, SQL comparisons will be case-sensitive. Default is false;</p> <h3>$parenthesis_significant</h3>
<p>If true, SQL comparison will preserve and report difference in nested parenthesis. Useful while testing &quot;IN (( x ))&quot; vs &quot;IN ( x )&quot;. Defaults to false;</p> <h3>$order_by_asc_significant</h3>
<p>If true SQL comparison will consider &quot;ORDER BY foo ASC&quot; and &quot;ORDER BY foo&quot; to be different. Default is false;</p> <h3>$sql_differ</h3>
<p>When &quot;eq_sql&quot; returns false, the global variable $sql_differ contains the SQL portion where a difference was encountered.</p> <h2>SEE ALSO</h2>
<p>SQL::Abstract, Test::More, Test::Builder.</p> <h2>AUTHORS</h2>
<p>Laurent Dami &lt;laurent.dami AT etat geneve ch&gt;</p>
<p>Norbert Buchmuller &lt;norbi@nix.hu&gt;</p>
<p>Peter Rabbitson &lt;ribasushi@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008 by Laurent Dami.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
