---
title: "Catalyst::Stats(3)"
name: "catalyst-stats"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-stats/"
description: "Catalyst::Stats – Catalyst Timing Statistics Class"
---

<p>Catalyst::Stats – Catalyst Timing Statistics Class</p> <h2>SYNOPSIS</h2>
<pre><code>    $stats = $c-&gt;stats;
    $stats-&gt;enable(1);
    $stats-&gt;profile($comment);
    $stats-&gt;profile(begin =&gt; $block_name, comment =&gt;$comment);
    $stats-&gt;profile(end =&gt; $block_name);
    $elapsed = $stats-&gt;elapsed;
    $report = $stats-&gt;report;</code></pre><p>See Catalyst.</p><h2>DESCRIPTION</h2>
<p>This module provides the default, simple timing stats collection functionality for Catalyst. If you want something different set &quot;MyApp-&gt;stats_class&quot; in your application module, e.g.:</p>

<pre>    __PACKAGE__-&gt;stats_class( &quot;My::Stats&quot; );
</pre>
<p>If you write your own, your stats object is expected to provide the interface described here.</p>
<p>Catalyst uses this class to report timings of component actions. You can add profiling points into your own code to get deeper insight. Typical usage might be like this:</p>

<pre>  sub mysub {
    my ($c, ...) = @_;
    $c-&gt;stats-&gt;profile(begin =&gt; &quot;mysub&quot;);
    # code goes here
    ...
    $c-&gt;stats-&gt;profile(&quot;starting critical bit&quot;);
    # code here too
    ...
    $c-&gt;stats-&gt;profile(&quot;completed first part of critical bit&quot;);
    # more code
    ...
    $c-&gt;stats-&gt;profile(&quot;completed second part of critical bit&quot;);
    # more code
    ...
    $c-&gt;stats-&gt;profile(end =&gt; &quot;mysub&quot;);
  }
</pre>
<p>Supposing mysub was called from the action &quot;process&quot; inside a Catalyst Controller called &quot;service&quot;, then the reported timings for the above example might look something like this:</p>

<pre>  .----------------------------------------------------------------+-----------.
  | Action                                                         | Time      |
  +----------------------------------------------------------------+-----------+
  | /service/process                                               | 1.327702s |
  |  mysub                                                         | 0.555555s |
  |   - starting critical bit                                      | 0.111111s |
  |   - completed first part of critical bit                       | 0.333333s |
  |   - completed second part of critical bit                      | 0.111000s |
  | /end                                                           | 0.000160s |
  '----------------------------------------------------------------+-----------'
</pre>
<p>which means mysub took 0.555555s overall, it took 0.111111s to reach the critical bit, the first part of the critical bit took 0.333333s, and the second part 0.111s.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Constructor.</p>

<pre>    $stats = Catalyst::Stats-&gt;new;
</pre> <h3>enable</h3>
<pre>    $stats-&gt;enable(0);
    $stats-&gt;enable(1);
</pre>
<p>Enable or disable stats collection. By default, stats are enabled after object creation.</p> <h3>profile</h3>
<pre>    $stats-&gt;profile($comment);
    $stats-&gt;profile(begin =&gt; $block_name, comment =&gt;$comment);
    $stats-&gt;profile(end =&gt; $block_name);
</pre>
<p>Marks a profiling point. These can appear in pairs, to time the block of code between the begin/end pairs, or by themselves, in which case the time of execution to the previous profiling point will be reported.</p>
<p>The argument may be either a single comment string or a list of name-value pairs. Thus the following are equivalent:</p>

<pre>    $stats-&gt;profile($comment);
    $stats-&gt;profile(comment =&gt; $comment);
</pre>
<p>The following key names/values may be used:</p>
<ul> <li>begin =&gt; ACTION <p>Marks the beginning of a block. The value is used in the description in the timing report.</p> </li> <li>end =&gt; ACTION <p>Marks the end of the block. The name given must match a previous 'begin'. Correct nesting is recommended, although this module is tolerant of blocks that are not correctly nested, and the reported timings should accurately reflect the time taken to execute the block whether properly nested or not.</p> </li> <li>comment =&gt; COMMENT <p>Comment string; use this to describe the profiling point. It is combined with the block action (if any) in the timing report description field.</p> </li> <li>uid =&gt; UID <p>Assign a predefined unique ID. This is useful if, for whatever reason, you wish to relate a profiling point to a different parent than in the natural execution sequence.</p> </li> <li>parent =&gt; UID <p>Explicitly relate the profiling point back to the parent with the specified UID. The profiling point will be ignored if the UID has not been previously defined.</p> </li>
</ul>
<p>Returns the UID of the current point in the profile tree. The UID is automatically assigned if not explicitly given.</p> <h3>created</h3>
<pre>    ($seconds, $microseconds) = $stats-&gt;created;
</pre>
<p>Returns the time the object was created, in &quot;gettimeofday&quot; format, with Unix epoch seconds followed by microseconds.</p> <h3>elapsed</h3>
<pre>    $elapsed = $stats-&gt;elapsed
</pre>
<p>Get the total elapsed time (in seconds) since the object was created.</p> <h3>report</h3>
<pre>    print $stats-&gt;report .&quot;\n&quot;;
    $report = $stats-&gt;report;
    @report = $stats-&gt;report;
</pre>
<p>In scalar context, generates a textual report. In array context, returns the array of results where each row comprises:</p>

<pre>    [ depth, description, time, rollup ]
</pre>
<p>The depth is the calling stack level of the profiling point.</p>
<p>The description is a combination of the block name and comment.</p>
<p>The time reported for each block is the total execution time for the block, and the time associated with each intermediate profiling point is the elapsed time from the previous profiling point.</p>
<p>The 'rollup' flag indicates whether the reported time is the rolled up time for the block, or the elapsed time from the previous profiling point.</p> <h2>COMPATIBILITY METHODS</h2>
<p>Some components might expect the stats object to be a regular Tree::Simple object. We've added some compatibility methods to handle this scenario:</p> <h3>accept</h3> <h3>addChild</h3> <h3>setNodeValue</h3> <h3>getNodeValue</h3> <h3>traverse</h3> <h2>SEE ALSO</h2>
<p>Catalyst</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
