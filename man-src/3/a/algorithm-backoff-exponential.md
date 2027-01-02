---
title: "Algorithm::Backoff::Exponential(3)"
name: "algorithm-backoff-exponential"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-backoff-exponential/"
description: "Algorithm::Backoff::Exponential – Backoff exponentially"
---

<p>Algorithm::Backoff::Exponential – Backoff exponentially</p> <h2>VERSION</h2>
<p>This document describes version 0.010 of Algorithm::Backoff::Exponential (from Perl distribution Algorithm-Backoff), released on 2024-02-24.</p> <h2>SYNOPSIS</h2>
<pre><code> use Algorithm::Backoff::Exponential;
 # 1. instantiate
 my $ab = Algorithm::Backoff::Exponential-&gt;new(
     #consider_actual_delay =&gt; 1, # optional, default 0
     #max_actual_duration   =&gt; 0, # optional, default 0 (retry endlessly)
     #max_attempts          =&gt; 0, # optional, default 0 (retry endlessly)
     #jitter_factor         =&gt; 0.25, # optional, default 0
     initial_delay          =&gt; 5, # required
     #max_delay             =&gt; 100, # optional
     #exponent_base         =&gt; 2, # optional, default 2 (binary exponentiation)
     #delay_on_success      =&gt; 0, # optional, default 0
 );
 # 2. log success/failure and get a new number of seconds to delay, timestamp is
 # optional but must be monotonically increasing.
 # for example, using the parameters initial_delay=5, max_delay=100:
 my $secs;
 $secs = $ab-&gt;failure();   # =&gt;  5 (= initial_delay)
 $secs = $ab-&gt;failure();   # =&gt; 10 (5 * 2^1)
 $secs = $ab-&gt;failure();   # =&gt; 20 (5 * 2^2)
 $secs = $ab-&gt;failure();   # =&gt; 33 (5 * 2^3 - 7)
 $secs = $ab-&gt;failure();   # =&gt; 80 (5 * 2^4)
 $secs = $ab-&gt;failure();   # =&gt; 100 ( min(5 * 2^5, 100) )
 $secs = $ab-&gt;success();   # =&gt; 0 (= delay_on_success)</code></pre><p>Illustration using CLI show-backoff-delays (10 failures followed by 3 successes):</p><pre><code> % show-backoff-delays -a Exponential --initial-delay 1 --max-delay 200 \
     0 0 0 0 0   0 0 0 0 0   1 1 1
 1
 2
 4
 8
 16
 32
 64
 128
 200
 200
 0
 0
 0</code></pre><h2>DESCRIPTION</h2>
<p>This backoff algorithm calculates the next delay as:</p>

<pre> initial_delay * exponent_base ** (attempts-1)
</pre>
<p>Only the &quot;initial_delay&quot; is required. &quot;exponent_base&quot; is 2 by default (binary exponential). For the first failure attempt (&quot;attempts&quot; = 1) the delay equals the initial delay. Then it is doubled, quadrupled, and so on (using the default exponent base of 2).</p>
<p>There are limits on the number of attempts (`max_attempts`) and total duration (`max_actual_duration`).</p>
<p>It is recommended to add a jitter factor, e.g. 0.25 to add some randomness to avoid &quot;thundering herd problem&quot;.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Usage:</p>

<pre> new(%args) -&gt; obj
</pre>
<p>This function is not exported.</p>
<p>Arguments ('*' denotes required arguments):</p>
<ul> <li><b>consider_actual_delay</b> =&gt; <i>bool</i> (default: 0) <p>Whether to consider actual delay.</p> <p>If set to true, will take into account the actual delay (timestamp difference). For example, when using the Constant strategy of delay=2, you log <b>failure()</b> again right after the previous <b>failure()</b> (i.e. specify the same timestamp). <b>failure()</b> will then return ~2+2 = 4 seconds. On the other hand, if you waited 2 seconds before calling <b>failure()</b> again (i.e. specify the timestamp that is 2 seconds larger than the previous timestamp), <b>failure()</b> will return 2 seconds. And if you waited 4 seconds or more, <b>failure()</b> will return 0.</p> </li> <li><b>delay_on_success</b> =&gt; <i>ufloat</i> (default: 0) <p>Number of seconds to wait after a success.</p> </li> <li><b>exponent_base</b> =&gt; <i>ufloat</i> (default: 2) <p>(No description)</p> </li> <li><b>initial_delay</b>* =&gt; <i>ufloat</i> <p>Initial delay for the first attempt after failure, in seconds.</p> </li> <li><b>jitter_factor</b> =&gt; <i>float</i> <p>How much to add randomness.</p> <p>If you set this to a value larger than 0, the actual delay will be between a random number between original_delay * (1-jitter_factor) and original_delay * (1+jitter_factor). Jitters are usually added to avoid so-called &quot;thundering herd&quot; problem.</p> <p>The jitter will be applied to delay on failure as well as on success.</p> </li> <li><b>max_actual_duration</b> =&gt; <i>ufloat</i> (default: 0) <p>Maximum number of seconds for all of the attempts (0 means unlimited).</p> <p>If set to a positive number, will limit the number of seconds for all of the attempts. This setting is used to limit the amount of time you are willing to spend on a task. For example, when using the Exponential strategy of initial_delay=3 and max_attempts=10, the delays will be 3, 6, 12, 24, ... If failures are logged according to the suggested delays, and max_actual_duration is set to 21 seconds, then the third <b>failure()</b> will return -1 instead of 24 because 3+6+12 &gt;= 21, even though max_attempts has not been exceeded.</p> </li> <li><b>max_attempts</b> =&gt; <i>uint</i> (default: 0) <p>Maximum number consecutive failures before giving up.</p> <p>0 means to retry endlessly without ever giving up. 1 means to give up after a single failure (i.e. no retry attempts). 2 means to retry once after a failure. Note that after a success, the number of attempts is reset (as expected). So if max_attempts is 3, and if you fail twice then succeed, then on the next failure the algorithm will retry again for a maximum of 3 times.</p> </li> <li><b>max_delay</b> =&gt; <i>ufloat</i> <p>Maximum delay time, in seconds.</p> </li> <li><b>min_delay</b> =&gt; <i>ufloat</i> (default: 0) <p>Maximum delay time, in seconds.</p> </li>
</ul>
<p>Return value: (obj)</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Algorithm-Backoff&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Algorithm-Backoff&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;https://en.wikipedia.org/wiki/Exponential_backoff&gt;</p>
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
