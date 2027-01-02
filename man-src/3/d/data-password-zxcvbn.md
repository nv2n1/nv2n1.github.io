---
title: "Data::Password::zxcvbn(3)"
name: "data-password-zxcvbn"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-password-zxcvbn/"
description: "Data::Password::zxcvbn – Dropbox's password estimation logic"
---

<p>Data::Password::zxcvbn – Dropbox's password estimation logic</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Password::zxcvbn qw(password_strength);
  my $strength = password_strength($my_password);
  warn $strength-&gt;{warning} if $strength-&gt;{score} &lt; 3;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Perl port of Dropbox's password strength estimation library, &quot;zxcvbn&quot; &lt;https://github.com/dropbox/zxcvbn&gt;.</p>
<p>The code layout has been reworked to be generally nicer (e.g. we use classes instead of dispatch tables, all data structures are immutable) and to pre-compute more (e.g. the dictionaries are completely pre-built, instead of being partially computed at run time).</p>
<p>The code has been tested against the Python port's &lt;https://github.com/dwolfhub/zxcvbn-python&gt; <i>password_expected_value.json</i> test. When the dictionaries contain exactly the same data (including some words that are loaded wrongly by the Javascript and Python code, due to escaping issues), our results are identical. With the dictionaries as provided in this distribution, the results (estimated number of guesses) are still within 1%.</p> <h2>FUNCTIONS</h2> <h3>&quot;password_strength&quot;</h3>
<pre>  my $strength = password_strength($password);
</pre>
<p>This is the main entry point for the library, and the only function you usually care about.</p>
<p>It analyses the given string, finding the easiest way that a password cracking algorithm would guess it, and reports on its findings.</p>
<p><i>Return value</i></p>
<p>The return value is a hashref, with these keys:</p>
<ul> <li>&quot;guesses&quot; <p>estimated guesses needed to crack password</p> </li> <li>&quot;guesses_log10&quot; <p>order of magnitude of &quot;guesses&quot;</p> </li> <li>&quot;crack_times_seconds&quot; <p>hashref of back-of-the-envelope crack time estimations, in seconds, based on a few scenarios:</p> </li>
</ul> <ul> <li>&quot;online_throttling_100_per_hour&quot; <p>online attack on a service that rate-limits authentication attempts</p> </li> <li>&quot;online_no_throttling_10_per_second&quot; <p>online attack on a service that doesn't rate-limit, or where an attacker has outsmarted rate-limiting.</p> </li> <li>&quot;offline_slow_hashing_1e4_per_second&quot; <p>offline attack. assumes multiple attackers, proper user-unique salting, and a slow hash function with moderate work factor, such as bcrypt, scrypt, PBKDF2.</p> </li> <li>&quot;offline_fast_hashing_1e10_per_second&quot; <p>offline attack with user-unique salting but a fast hash function like SHA-1, SHA-256 or MD5. A wide range of reasonable numbers anywhere from one billion - one trillion guesses per second, depending on number of cores and machines; ball-parking at 10B/sec.</p> </li>
</ul> 
<ul> <li>&quot;crack_times_display&quot; <p>same keys as &quot;crack_times_seconds&quot;, but more useful for display: the values are arrayrefs &quot;[&quot;english string&quot;,$value]&quot; that can be passed to I18N libraries like &quot;Locale::Maketext&quot; to get localised versions with proper plurals</p> </li> <li>&quot;score&quot; <p>Integer from 0-4 (useful for implementing a strength bar):</p> </li>
</ul> <ul> <li>0 <p>too guessable: risky password. (&quot;guesses &lt; 10e3&quot;)</p> </li> <li>1 <p>very guessable: protection from throttled online attacks. (&quot;guesses &lt; 10e6&quot;)</p> </li> <li>2 <p>somewhat guessable: protection from un-throttled online attacks. (&quot;guesses &lt; 10e8&quot;)</p> </li> <li>3 <p>safely un-guessable: moderate protection from offline slow-hash scenario. (&quot;guesses &lt; 10e10&quot;)</p> </li> <li>4 <p>very un-guessable: strong protection from offline slow-hash scenario. (&quot;guesses &gt;= 10e10&quot;)</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;feedback&quot; <p>hashref, verbal feedback to help choose better passwords, contains useful information when &quot;score &lt;= 2&quot;:</p> </dd>
</dl> <ul> <li>&quot;warning&quot; <p>a string (sometimes empty), or an arrayref &quot;[$string,@values]&quot; suitable for localisation. Explains what's wrong, e.g. 'this is a top-10 common password'.</p> </li> <li>&quot;suggestions&quot; <p>a possibly-empty array of suggestions to help choose a less guessable password. e.g. 'Add another word or two'; again, elements can be strings or arrayrefs for localisation.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;matches&quot; <p>the list of patterns that zxcvbn based the guess calculation on; this is rarely useful to show to users</p> </dd>
</dl>
<p>All the objects in the returned value can be serialised to JSON, if you set &quot;convert_blessed&quot; or equivalent in your JSON library.</p>
<p><i>Options</i></p>

<pre>  my $strength = password_strength($password,\%options);
</pre>
<p>You can pass in several options to customise the behaviour of this function. From most-frequently useful:</p>
<ul> <li>&quot;user_input&quot; <p>the most useful option: a hashref of field names and values that should be considered &quot;obvious guesses&quot;, e.g. account name, user's real name, company name, &amp;c. (see &quot;Data::Password::zxcvbn::Match::UserInput&quot;)</p> </li> <li>&quot;max_score_for_feedback&quot; <p>the maximum &quot;&quot;score&quot;&quot; above which no feedback will be provided, defaults to 2; provide a higher value if you want feedback even on strong passwords</p> </li> <li>&quot;modules&quot; <p>arrayref of module names to use instead of the built-in &quot;Data::Password::zxcvbn::Match::*&quot; classes; if you want to <i>add</i> a module, you still have to list all the built-ins in this array; &quot;Data::Password::zxcvbn::Match::BruteForce&quot; is special, and if included here, it will be ignored</p> </li> <li>&quot;match_list_module&quot; <p>module name to use instead of &quot;Data::Password::zxcvbn::MatchList&quot; to run all the computations; the module should really be a subclass of that default one, with maybe some customised messages</p> </li> <li>&quot;ranked_dictionaries&quot;</li> <li>&quot;l33t_table&quot; <p>dictionaries and transliteration table, see &quot;Data::Password::zxcvbn::Match::Dictionary&quot;</p> </li> <li>&quot;graphs&quot; <p>adjacency graphs for keyboard-related spatial guesses, see &quot;Data::Password::zxcvbn::Match::Spatial&quot;</p> </li> <li>&quot;regexes&quot; <p>which regexes to use, see &quot;Data::Password::zxcvbn::Match::Regex&quot;</p> </li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>the original implementation by Dropbox &lt;https://github.com/dropbox/zxcvbn&gt;</li> <li>the Python port &lt;https://github.com/dwolfhub/zxcvbn-python&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
