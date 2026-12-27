---
title: "TAP::Parser::Aggregator(3)"
name: "tap-parser-aggregator"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-aggregator/"
description: "TAP::Parser::Aggregator – Aggregate TAP::Parser results"
---

<p>TAP::Parser::Aggregator – Aggregate TAP::Parser results</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>    use TAP::Parser::Aggregator;
    my $aggregate = TAP::Parser::Aggregator-&gt;new;
    $aggregate-&gt;add( 't/00-load.t', $load_parser );
    $aggregate-&gt;add( 't/10-lex.t',  $lex_parser  );
    my $summary = &lt;&lt;'END_SUMMARY';
    Passed:  %s
    Failed:  %s
    Unexpectedly succeeded: %s
    END_SUMMARY
    printf $summary,
           scalar $aggregate-&gt;passed,
           scalar $aggregate-&gt;failed,
           scalar $aggregate-&gt;todo_passed;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;TAP::Parser::Aggregator&quot; collects parser objects and allows reporting/querying their aggregate results.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre> my $aggregate = TAP::Parser::Aggregator-&gt;new;
</pre>
<p>Returns a new &quot;TAP::Parser::Aggregator&quot; object.</p> <h3>Instance Methods</h3>
<p><i>&quot;add&quot;</i><i></i></p>

<pre>  $aggregate-&gt;add( $description =&gt; $parser );
</pre>
<p>The $description is usually a test file name (but only by convention.) It is used as a unique identifier (see e.g. &quot;parsers&quot;.) Reusing a description is a fatal error.</p>
<p>The $parser is a TAP::Parser object.</p>
<p><i>&quot;parsers&quot;</i><i></i></p>

<pre>  my $count   = $aggregate-&gt;parsers;
  my @parsers = $aggregate-&gt;parsers;
  my @parsers = $aggregate-&gt;parsers(@descriptions);
</pre>
<p>In scalar context without arguments, this method returns the number of parsers aggregated. In list context without arguments, returns the parsers in the order they were added.</p>
<p>If @descriptions is given, these correspond to the keys used in each call to the <b>add()</b> method. Returns an array of the requested parsers (in the requested order) in list context or an array reference in scalar context.</p>
<p>Requesting an unknown identifier is a fatal error.</p>
<p><i>&quot;descriptions&quot;</i><i></i></p>
<p>Get an array of descriptions in the order in which they were added to the aggregator.</p>
<p><i>&quot;start&quot;</i><i></i></p>
<p>Call &quot;start&quot; immediately before adding any results to the aggregator. Among other times it records the start time for the test run.</p>
<p><i>&quot;stop&quot;</i><i></i></p>
<p>Call &quot;stop&quot; immediately after adding all test results to the aggregator.</p>
<p><i>&quot;elapsed&quot;</i><i></i></p>
<p>Elapsed returns a Benchmark object that represents the running time of the aggregated tests. In order for &quot;elapsed&quot; to be valid you must call &quot;start&quot; before running the tests and &quot;stop&quot; immediately afterwards.</p>
<p><i>&quot;elapsed_timestr&quot;</i><i></i></p>
<p>Returns a formatted string representing the runtime returned by elapsed(). This lets the caller not worry about Benchmark.</p>
<p><i>&quot;all_passed&quot;</i><i></i></p>
<p>Return true if all the tests passed and no parse errors were detected.</p>
<p><i>&quot;get_status&quot;</i><i></i></p>
<p>Get a single word describing the status of the aggregated tests. Depending on the outcome of the tests returns 'PASS', 'FAIL' or 'NOTESTS'. This token is understood by CPAN::Reporter.</p> <h3>Summary methods</h3>
<p>Each of the following methods will return the total number of corresponding tests if called in scalar context. If called in list context, returns the descriptions of the parsers which contain the corresponding tests (see &quot;add&quot; for an explanation of description.</p>
<ul> <li>failed</li> <li>parse_errors</li> <li>passed</li> <li>planned</li> <li>skipped</li> <li>todo</li> <li>todo_passed</li> <li>wait</li> <li>exit</li>
</ul>
<p>For example, to find out how many tests unexpectedly succeeded (TODO tests which passed when they shouldn't):</p>

<pre> my $count        = $aggregate-&gt;todo_passed;
 my @descriptions = $aggregate-&gt;todo_passed;
</pre>
<p>Note that &quot;wait&quot; and &quot;exit&quot; are the totals of the wait and exit statuses of each of the tests. These values are totalled only to provide a true value if any of them are non-zero.</p>
<p><i>&quot;total&quot;</i><i></i></p>

<pre>  my $tests_run = $aggregate-&gt;total;
</pre>
<p>Returns the total number of tests run.</p>
<p><i>&quot;has_problems&quot;</i><i></i></p>

<pre>  if ( $parser-&gt;has_problems ) {
      ...
  }
</pre>
<p>Identical to &quot;has_errors&quot;, but also returns true if any TODO tests unexpectedly succeeded. This is more akin to &quot;warnings&quot;.</p>
<p><i>&quot;has_errors&quot;</i><i></i></p>

<pre>  if ( $parser-&gt;has_errors ) {
      ...
  }
</pre>
<p>Returns true if <i>any</i> of the parsers failed. This includes:</p>
<ul> <li>Failed tests</li> <li>Parse errors</li> <li>Bad exit or wait status</li>
</ul>
<p><i>&quot;todo_failed&quot;</i><i></i></p>

<pre>  # deprecated in favor of 'todo_passed'.  This method was horribly misnamed.
</pre>
<p>This was a badly misnamed method. It indicates which TODO tests unexpectedly succeeded. Will now issue a warning and call &quot;todo_passed&quot;.</p> <h2>See Also</h2>
<p>TAP::Parser</p>
<p>TAP::Harness</p>
