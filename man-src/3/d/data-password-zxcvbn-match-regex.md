---
title: "Data::Password::zxcvbn::Match::Regex(3)"
name: "data-password-zxcvbn-match-regex"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-password-zxcvbn-match-regex/"
description: "Data::Password::zxcvbn::Match::Regex – match class for recognisable patterns in passwords"
---

<p>Data::Password::zxcvbn::Match::Regex – match class for recognisable patterns in passwords</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>DESCRIPTION</h2>
<p>This class represents the guess that a certain substring of a password can be guessed by enumerating small languages described by regular expressions. By default, the only regex used is one that matches recent years (yes, this is very similar to what &quot;Date&quot; does).</p> <h2>ATTRIBUTES</h2> <h3>&quot;regexes&quot;</h3>
<p>Hashref, the regular expressions that were tried to get this match. The values are arrayrefs with 2 elements: the regex itself, and the estimated number of guesses per character; for example:</p>

<pre>  digits =&gt; [ qr[(\p{Nd}+)], 10 ],
</pre> <h3>&quot;regex_name&quot;</h3>
<p>The name of the regex that matched the token.</p> <h2>METHODS</h2> <h3>&quot;make&quot;</h3>
<pre>  my @matches = @{ Data::Password::zxcvbn::Match::Regex-&gt;make(
    $password,
    { # this is the default
      regexes =&gt; \%Data::Password::zxcvbn::Match::Regex::regexes_limited,
    },
  ) };
</pre>
<p>Scans the $password for substrings that match regexes in &quot;regexes&quot;.</p>
<p>By default, the only regex that's used is one that matches recent years expressed as 4 digits. More patterns are available as &quot;\%Data::Password::zxcvbn::Match::Regex::regexes&quot; (which you can also get if you say &quot;regexes =&gt; 'all'&quot;), or you can pass in your own hashref.</p> <h3>&quot;estimate_guesses&quot;</h3>
<p>For the &quot;recent_year&quot; regex, the number of guesses is the number of years between the value represented by the token and a reference year (currently 2017).</p>
<p>For all other regexes, the number of guesses is exponential on the length of the token, using as base the second element of the matching pattern (i.e. &quot;$self-&gt;regexes-&gt;{$self-&gt;regex_name}[1]&quot;).</p> <h3>&quot;feedback_warning&quot;</h3> <h3>&quot;feedback_suggestions&quot;</h3>
<p>This class suggests not using recent years. At the moment, there's no feedback for other regexes.</p> <h3>&quot;fields_for_json&quot;</h3>
<p>The JSON serialisation for matches of this class will contain &quot;token i j guesses guesses_log10 regex_name&quot;.</p> <h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
