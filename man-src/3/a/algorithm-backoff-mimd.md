---
title: "Algorithm::Backoff::MIMD(3)"
name: "algorithm-backoff-mimd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-backoff-mimd/"
description: "Algorithm::Backoff::MIMD – Multiplicative Increment, Multiplicative Decrement (MIMD) backoff"
---

<p>Algorithm::Backoff::MIMD – Multiplicative Increment, Multiplicative Decrement (MIMD) backoff</p> <h2>VERSION</h2>
<p>This document describes version 0.010 of Algorithm::Backoff::MIMD (from Perl distribution Algorithm-Backoff), released on 2024-02-24.</p> <h2>SYNOPSIS</h2>
<pre><code> use Algorithm::Backoff::MIMD;
 # 1. instantiate
 my $ab = Algorithm::Backoff::MIMD-&gt;new(
     #consider_actual_delay =&gt; 1, # optional, default 0
     #max_actual_duration   =&gt; 0, # optional, default 0 (retry endlessly)
     #max_attempts          =&gt; 0, # optional, default 0 (retry endlessly)
     #jitter_factor         =&gt; 0.25, # optional, default 0
     min_delay              =&gt; 2, # optional, default 0
     #max_delay             =&gt; 100, # optional
     initial_delay              =&gt; 3,   # required
     delay_multiple_on_failure  =&gt; 2,   # required
     delay_multiple_on_success  =&gt; 0.5, # required
 );
 # 2. log success/failure and get a new number of seconds to delay, timestamp is
 # optional but must be monotonically increasing.
 # for example, using the parameters initial_delay=3,
 # delay_multiple_on_failure=2, delay_multiple_on_success=0.5, min_delay=2:
 my $secs;
 $secs = $ab-&gt;failure();   # =&gt; 3    (= initial_delay)
 $secs = $ab-&gt;failure();   # =&gt; 6    (3 * 2)
 $secs = $ab-&gt;failure();   # =&gt; 12   (6 * 2)
 $secs = $ab-&gt;success();   # =&gt; 6    (12 * 0.5)
 $secs = $ab-&gt;success();   # =&gt; 3    (6 * 0.5)
 $secs = $ab-&gt;success();   # =&gt; 2    (max(3*0.5, min_delay=2))
 $secs = $ab-&gt;failure();   # =&gt; 4    (2 * 2)</code></pre><p>Illustration using CLI show-backoff-delays (4 failures followed by 5 successes, followed by 3 failures):</p><pre><code> % show-backoff-delays -a MIMD --initial-delay 3 --min-delay 2 \
     --delay-multiple-on-failure 2 --delay-multiple-on-success 0.5 \
     0 0 0 0   1 1 1 1 1   0 0 0
 3
 6
 12
 24
 12
 6
 3
 2
 2
 4
 8
 16</code></pre><h2>DESCRIPTION</h2>
<p>Upon failure, this backoff algorithm calculates the next delay as:</p>

<pre> D1 = initial_delay
 D2 = max(min(D1 * delay_multiple_on_failure, max_delay), min_delay)
 ...
</pre>
<p>Upon success, the next delay is calculated as:</p>

<pre> D1 = initial_delay
 D2 = max(min(D1 * delay_multiple_on_success, max_delay), min_delay)
 ...
</pre>
<p>&quot;initial_delay&quot;, &quot;delay_multiple_on_failure&quot;, and &quot;delay_multiple_on_success&quot; are required. &quot;initial_delay&quot; and &quot;min_delay&quot; should be larger than zero; otherwise the next delays will all be zero.</p>
<p>There are limits on the number of attempts (`max_attempts`) and total duration (`max_actual_duration`).</p>
<p>It is recommended to add a jitter factor, e.g. 0.25 to add some randomness to avoid &quot;thundering herd problem&quot;.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Usage:</p>

<pre> new(%args) -&gt; obj
</pre>
<p>This function is not exported.</p>
<p>Arguments ('*' denotes required arguments):</p>
<ul> <li><b>consider_actual_delay</b> =&gt; <i>bool</i> (default: 0) <p>Whether to consider actual delay.</p> <p>If set to true, will take into account the actual delay (timestamp difference). For example, when using the Constant strategy of delay=2, you log <b>failure()</b> again right after the previous <b>failure()</b> (i.e. specify the same timestamp). <b>failure()</b> will then return ~2+2 = 4 seconds. On the other hand, if you waited 2 seconds before calling <b>failure()</b> again (i.e. specify the timestamp that is 2 seconds larger than the previous timestamp), <b>failure()</b> will return 2 seconds. And if you waited 4 seconds or more, <b>failure()</b> will return 0.</p> </li> <li><b>delay_multiple_on_failure</b>* =&gt; <i>ufloat</i> <p>How much to multiple previous delay, upon failure (e.g. 1.5).</p> </li> <li><b>delay_multiple_on_success</b>* =&gt; <i>ufloat</i> <p>How much to multiple previous delay, upon success (e.g. 0.5).</p> </li> <li><b>initial_delay</b>* =&gt; <i>ufloat</i> <p>Initial delay for the first attempt after failure, in seconds.</p> </li> <li><b>jitter_factor</b> =&gt; <i>float</i> <p>How much to add randomness.</p> <p>If you set this to a value larger than 0, the actual delay will be between a random number between original_delay * (1-jitter_factor) and original_delay * (1+jitter_factor). Jitters are usually added to avoid so-called &quot;thundering herd&quot; problem.</p> <p>The jitter will be applied to delay on failure as well as on success.</p> </li> <li><b>max_actual_duration</b> =&gt; <i>ufloat</i> (default: 0) <p>Maximum number of seconds for all of the attempts (0 means unlimited).</p> <p>If set to a positive number, will limit the number of seconds for all of the attempts. This setting is used to limit the amount of time you are willing to spend on a task. For example, when using the Exponential strategy of initial_delay=3 and max_attempts=10, the delays will be 3, 6, 12, 24, ... If failures are logged according to the suggested delays, and max_actual_duration is set to 21 seconds, then the third <b>failure()</b> will return -1 instead of 24 because 3+6+12 &gt;= 21, even though max_attempts has not been exceeded.</p> </li> <li><b>max_attempts</b> =&gt; <i>uint</i> (default: 0) <p>Maximum number consecutive failures before giving up.</p> <p>0 means to retry endlessly without ever giving up. 1 means to give up after a single failure (i.e. no retry attempts). 2 means to retry once after a failure. Note that after a success, the number of attempts is reset (as expected). So if max_attempts is 3, and if you fail twice then succeed, then on the next failure the algorithm will retry again for a maximum of 3 times.</p> </li> <li><b>max_delay</b> =&gt; <i>ufloat</i> <p>Maximum delay time, in seconds.</p> </li> <li><b>min_delay</b> =&gt; <i>ufloat</i> (default: 0) <p>Maximum delay time, in seconds.</p> </li>
</ul>
<p>Return value: (obj)</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Algorithm-Backoff&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Algorithm-Backoff&gt;.</p> <h2>SEE ALSO</h2>
<p>Algorithm::Backoff::LILD</p>
<p>Algorithm::Backoff::LIMD</p>
<p>Algorithm::Backoff::MILD</p>
<p>Algorithm::Backoff</p>
<p>Other &quot;Algorithm::Backoff::*&quot; classes.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024, 2019 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Algorithm-Backoff&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
