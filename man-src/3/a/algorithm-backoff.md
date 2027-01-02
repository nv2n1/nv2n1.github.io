---
title: "Algorithm::Backoff(3)"
name: "algorithm-backoff"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-backoff/"
description: "Algorithm::Backoff – Various backoff strategies for retry"
---

<p>Algorithm::Backoff – Various backoff strategies for retry</p> <h2>VERSION</h2>
<p>This document describes version 0.010 of Algorithm::Backoff (from Perl distribution Algorithm-Backoff), released on 2024-02-24.</p> <h2>SYNOPSIS</h2>
<pre><code> # 1. pick a strategy and instantiate
 use Algorithm::Backoff::Constant;
 my $ab = Algorithm::Backoff::Constant-&gt;new(
     delay             =&gt; 2, # required
     #delay_on_success =&gt; 0, # optional, default 0
 );
 # 2. log success/failure and get a new number of seconds to delay. if you don't
 # want to log for the current time, you can pass a timestamp (number of seconds
 # passed since some reference value, like a Unix epoch) as the argument, which
 # should be monotonically increasing.
 my $secs = $ab-&gt;failure(); # =&gt; 2
 my $secs = $ab-&gt;success(); # =&gt; 0
 my $secs = $ab-&gt;failure(); # =&gt; 2</code></pre><h2>DESCRIPTION</h2>
<p>This distribution provides several classes that implement various backoff strategies for setting delay between retry attempts.</p>
<p>This class (&quot;Algorithm::Backoff&quot;) is a base class only.</p>
<p>Algorithm::Backoff does not actually provide a function/method to retry a piece of code. It only contains the backoff strategies and splits the actual delaying to another module (e.g. Retry::Backoff). This allows for things like printing/returning all the retries and their delay amounts without actually doing the delay (e.g. in show-backoff-delays script).</p> <h2>METHODS</h2> <h3>new</h3>
<p>Usage:</p>

<pre> new(%args) -&gt; obj
</pre>
<p>This function is not exported.</p>
<p>Arguments ('*' denotes required arguments):</p>
<ul> <li><b>jitter_factor</b> =&gt; <i>float</i> <p>How much to add randomness.</p> <p>If you set this to a value larger than 0, the actual delay will be between a random number between original_delay * (1-jitter_factor) and original_delay * (1+jitter_factor). Jitters are usually added to avoid so-called &quot;thundering herd&quot; problem.</p> <p>The jitter will be applied to delay on failure as well as on success.</p> </li> <li><b>max_attempts</b> =&gt; <i>uint</i> (default: 0) <p>Maximum number consecutive failures before giving up.</p> <p>0 means to retry endlessly without ever giving up. 1 means to give up after a single failure (i.e. no retry attempts). 2 means to retry once after a failure. Note that after a success, the number of attempts is reset (as expected). So if max_attempts is 3, and if you fail twice then succeed, then on the next failure the algorithm will retry again for a maximum of 3 times.</p> </li>
</ul>
<p>Return value: (obj)</p> <h3>success</h3>
<p>Usage:</p>

<pre> my $secs = $obj-&gt;success([ $timestamp ]);
</pre>
<p>Log a successful attempt. If not specified, $timestamp defaults to current Unix timestamp. Will return the suggested number of seconds to wait before doing another attempt.</p> <h3>failure</h3>
<p>Usage:</p>

<pre> my $secs = $obj-&gt;failure([ $timestamp ]);
</pre>
<p>Log a failed attempt. If not specified, $timestamp defaults to current Unix timestamp. Will return the suggested number of seconds to wait before doing another attempt, or -1 if it suggests that one gives up (e.g. if &quot;max_attempts&quot; parameter has been exceeded).</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Algorithm-Backoff&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Algorithm-Backoff&gt;.</p> <h2>SEE ALSO</h2>
<p>Retry::Backoff - an application of Algorithm::Backoff to retry a piece of code using various backoff strategies.</p>
<p>App::AlgorithmBackoffUtils - various CLI's related to Algorithm::Backoff.</p>
<p>Action::Retry - A prior art for Algorithm::Backoff. Somehow I didn't find this module before writing Algorithm::Backoff. But Algorithm::Backoff offers an alternative interface (a split of actual sleep/retry vs the algorithm), and some additional parameters (like delay on success and jitter factor), a lighter footprint (no Moo), and a couple more strategies.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Brendan Byrd &lt;brendan.byrd@grantstreet.com&gt;</li> <li>SineSwiper &lt;GitHub@ResonatorSoft.org&gt;</li>
</ul> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024, 2019 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Algorithm-Backoff&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
