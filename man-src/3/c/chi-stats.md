---
title: "CHI::Stats(3)"
name: "chi-stats"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-stats/"
description: "CHI::Stats – Record and report per-namespace cache statistics"
---

<p>CHI::Stats – Record and report per-namespace cache statistics</p> <h2>VERSION</h2>
<p>version 0.61</p> <h2>SYNOPSIS</h2>
<pre><code>    # Turn on statistics collection
    CHI-&gt;stats-&gt;enable();
    # Perform cache operations
    # Flush statistics to logs
    CHI-&gt;stats-&gt;flush();
    ...
    # Parse logged statistics
    my $results = CHI-&gt;stats-&gt;parse_stats_logs($file1, ...);</code></pre><h2>DESCRIPTION</h2>
<p>CHI can record statistics, such as number of hits, misses and sets, on a per-namespace basis and log the results to your Log::Any logger. You can then parse the logs to get a combined summary.</p>
<p>A single CHI::Stats object is maintained for each CHI root class, and tallies statistics over any number of CHI::Driver objects.</p>
<p>Statistics are reported when you call the &quot;flush&quot; method. You can choose to do this once at process end, or on a periodic basis.</p> <h2>METHODS</h2>
<dl> 
<dt>enable, disable, enabled</dt> 
<dd>Enable, disable, and query the current enabled status. <p>When stats are enabled, each new cache object will collect statistics. Enabling and disabling does not affect existing cache objects. e.g.</p>  <pre>    my $cache1 = CHI-&gt;new(...);
    CHI-&gt;stats-&gt;enable();
    # $cache1 will not collect statistics
    my $cache2 = CHI-&gt;new(...);
    CHI-&gt;stats-&gt;disable();
    # $cache2 will continue to collect statistics
    </pre> </dd> 
<dt>flush</dt> 
<dd>Log all statistics to Log::Any (at Info level in the CHI::Stats category), then clear statistics from memory. There is one log message for each distinct triplet of root class, cache label, and namespace. Each log message contains the string &quot;CHI stats:&quot; followed by a JSON encoded hash of statistics. e.g.  <pre>    CHI stats: {&quot;absent_misses&quot;:1,&quot;label&quot;:&quot;File&quot;,&quot;end_time&quot;:1338410398,
       &quot;get_time_ms&quot;:5,&quot;namespace&quot;:&quot;Foo&quot;,&quot;root_class&quot;:&quot;CHI&quot;,
       &quot;set_key_size&quot;:6,&quot;set_time_ms&quot;:23,&quot;set_value_size&quot;:20,&quot;sets&quot;:1,
       &quot;start_time&quot;:1338409391}
    </pre> </dd> 
<dt>parse_stats_logs</dt> 
<dd>Accepts one or more stats log files as parameters. Parses the logs and returns a listref of stats hashes by root class, cache label, and namespace. e.g.  <pre>    [
        {
            root_class     =&gt; 'CHI',
            label          =&gt; 'File',
            namespace      =&gt; 'Foo',
            absent_misses  =&gt; 100,
            avg_compute_time_ms =&gt; 23,
            ...
        },
        {
            root_class     =&gt; 'CHI',
            label          =&gt; 'File',
            namespace      =&gt; 'Bar',
            ...
        },
    ]
    </pre> <p>Lines with the same root class, cache label, and namespace are summed together. Non-stats lines are ignored. The parser will ignore anything on the line before the &quot;CHI stats:&quot; string, e.g. a timestamp.</p> <p>Each parameter to this method may be a filename or a reference to an open filehandle.</p> </dd>
</dl> <h2>STATISTICS</h2>
<p>The following statistics are tracked in the logs:</p>
<ul> <li>&quot;absent_misses&quot; - Number of gets that failed due to item not being in the cache</li> <li>&quot;compute_time_ms&quot; - Total time spent computing missed results in compute, in ms (divide by number of computes to get average). i.e. the amount of time spent in the code reference passed as the third argument to <b>compute()</b>.</li> <li>&quot;computes&quot; - Number of compute calls</li> <li>&quot;expired_misses&quot; - Number of gets that failed due to item expiring</li> <li>&quot;get_errors&quot; - Number of caught runtime errors during gets</li> <li>&quot;get_time_ms&quot; - Total time spent in get operation, in ms (divide by number of gets to get average)</li> <li>&quot;hits&quot; - Number of gets that succeeded</li> <li>&quot;set_key_size&quot; - Number of bytes in set keys (divide by number of sets to get average)</li> <li>&quot;set_value_size&quot; - Number of bytes in set values (divide by number of sets to get average)</li> <li>&quot;set_time_ms&quot; - Total time spent in set operation, in ms (divide by number of sets to get average)</li> <li>&quot;sets&quot; - Number of sets</li> <li>&quot;set_errors&quot; - Number of caught runtime errors during sets</li>
</ul>
<p>The following additional derived/aggregate statistics are computed by parse_stats_logs:</p>
<ul> <li>&quot;misses&quot; - &quot;absent_misses&quot; + &quot;expired_misses&quot;</li> <li>&quot;gets&quot; - &quot;hits&quot; + &quot;misses&quot;</li> <li>&quot;avg_compute_time_ms&quot; - &quot;compute_time_ms&quot; / &quot;computes&quot;</li> <li>&quot;avg_get_time_ms&quot; - &quot;get_time_ms&quot; / &quot;gets&quot;</li> <li>&quot;avg_set_time_ms&quot; - &quot;set_time_ms&quot; / &quot;sets&quot;</li> <li>&quot;avg_set_key_size&quot; - &quot;set_key_size&quot; / &quot;sets&quot;</li> <li>&quot;avg_set_value_size&quot; - &quot;set_value_size&quot; / &quot;sets&quot;</li> <li>&quot;hit_rate&quot; - &quot;hits&quot; / &quot;gets&quot;</li>
</ul> <h2>SEE ALSO</h2>
<p>CHI</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
