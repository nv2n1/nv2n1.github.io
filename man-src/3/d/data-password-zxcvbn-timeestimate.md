---
title: "Data::Password::zxcvbn::TimeEstimate(3)"
name: "data-password-zxcvbn-timeestimate"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-password-zxcvbn-timeestimate/"
description: "Data::Password::zxcvbn::TimeEstimate – functions to estimate cracking times"
---

<p>Data::Password::zxcvbn::TimeEstimate – functions to estimate cracking times</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Password::zxcvbn::TimeEstimate qw(estimate_attack_times);
  my $estimates = estimate_attack_times($number_of_guesses);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions for back-of-the-envelope crack time estimations, in seconds, based on a few scenarios.</p> <h2>FUNCTIONS</h2> <h3>&quot;estimate_attack_times&quot;</h3>
<pre>  my $estimates = estimate_attack_times($number_of_guesses);
</pre>
<p>Returns a hashref with two keys:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;crack_times_seconds&quot; <p>hashref of back-of-the-envelope crack time estimations, in seconds, based on a few scenarios:</p> </dd>
</dl> <ul> <li>&quot;online_throttling_100_per_hour&quot; <p>online attack on a service that rate-limits authentication attempts</p> </li> <li>&quot;online_no_throttling_10_per_second&quot; <p>online attack on a service that doesn't rate-limit, or where an attacker has outsmarted rate-limiting.</p> </li> <li>&quot;offline_slow_hashing_1e4_per_second&quot; <p>offline attack. assumes multiple attackers, proper user-unique salting, and a slow hash function with moderate work factor, such as bcrypt, scrypt, PBKDF2.</p> </li> <li>&quot;offline_fast_hashing_1e10_per_second&quot; <p>offline attack with user-unique salting but a fast hash function like SHA-1, SHA-256 or MD5. A wide range of reasonable numbers anywhere from one billion - one trillion guesses per second, depending on number of cores and machines; ball-parking at 10B/sec.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;crack_times_display&quot; <p>same keys as &quot;crack_times_seconds&quot;, but more useful for display: the values are arrayrefs &quot;[&quot;english string&quot;,$value]&quot; that can be passed to I18N libraries like &quot;Locale::Maketext&quot; to get localised versions with proper plurals</p> </dd>
</dl> <h3>&quot;guesses_to_score&quot;</h3>
<pre> my $score = guesses_to_score($number_of_guesses);
</pre>
<p>Returns an integer from 0-4 (useful for implementing a strength bar):</p>
<ul> <li>0 <p>too guessable: risky password. (&quot;guesses &lt; 10e3&quot;)</p> </li> <li>1 <p>very guessable: protection from throttled online attacks. (&quot;guesses &lt; 10e6&quot;)</p> </li> <li>2 <p>somewhat guessable: protection from un-throttled online attacks. (&quot;guesses &lt; 10e8&quot;)</p> </li> <li>3 <p>safely un-guessable: moderate protection from offline slow-hash scenario. (&quot;guesses &lt; 10e10&quot;)</p> </li> <li>4 <p>very un-guessable: strong protection from offline slow-hash scenario. (&quot;guesses &gt;= 10e10&quot;)</p> </li>
</ul> <h3>&quot;display_time&quot;</h3>
<pre>  my ($string,@values) = @{ display_time($time) };
  print My::Localise-&gt;get_handle-&gt;maketext($string,@values);
</pre>
<p>Given a $time in seconds, returns an arrayref suitable for &quot;Locale::Maketext&quot;, like:</p>

<pre> [ 'quant,_1,day', 23 ]
</pre> <h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
