---
title: "Data::ObjectDriver::Profiler(3)"
name: "data-objectdriver-profiler"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver-profiler/"
description: "Data::ObjectDriver::Profiler – Query profiling"
---

<p>Data::ObjectDriver::Profiler – Query profiling</p> <h2>SYNOPSIS</h2>
<pre><code>    my $profiler = Data::ObjectDriver-&gt;profiler;
    my $stats = $profiler-&gt;statistics;
    my $total = $stats-&gt;{'DBI:total_queries'};
    my $log = $profiler-&gt;query_log;
    $profiler-&gt;reset;</code></pre><h2>USAGE</h2> <h3>$Data::ObjectDriver::PROFILE</h3>
<p>To turn on profiling, set <i>$Data::ObjectDriver::PROFILE</i><i></i> to a true value. Alternatively, you can set the <i>DOD_PROFILE</i> environment variable to a true value before starting your application.</p> <h3>Data::ObjectDriver-&gt;profiler</h3>
<p>Profiling is global to <i>Data::ObjectDriver</i>, so the <i>Profiler</i> object is a global instance variable. To get it, call <i>Data::ObjectDriver-&gt;profiler</i>, which returns a <i>Data::ObjectDriver::Profiler</i> object.</p> <h3>$profiler-&gt;statistics</h3>
<p>Returns a hash reference of statistics about the queries that have been executed.</p> <h3>$profiler-&gt;query_log</h3>
<p>Returns a reference to an array of SQL queries as they were handed off to DBI. This means that placeholder variables are not substituted, so you'll end up with queries in the query log like &quot;SELECT title, difficulty FROM recipe WHERE recipe_id = ?&quot;.</p> <h3>$profiler-&gt;query_frequency</h3>
<p>Returns a reference to a hash containing, as keys, all of the SQL statements in the query log, where the value for each of the keys is a number representing the number of times the query was executed.</p> <h3>$profiler-&gt;reset</h3>
<p>Resets the statistics and the query log.</p> <h3>$profiler-&gt;total_queries</h3>
<p>Returns the total number of queries currently logged in the profiler.</p> <h3>$profiler-&gt;report_queries_by_type</h3>
<p>Returns a string containing a pretty report of information about the current number of each type of query in the profiler (e.g. &quot;SELECT&quot;, &quot;INSERT&quot;).</p> <h3>$profiler-&gt;report_query_frequency</h3>
<p>Returns a string containing a pretty report of information about the current query frequency information in the profiler.</p>
