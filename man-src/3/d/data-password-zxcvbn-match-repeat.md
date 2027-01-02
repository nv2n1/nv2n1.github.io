---
title: "Data::Password::zxcvbn::Match::Repeat(3)"
name: "data-password-zxcvbn-match-repeat"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-password-zxcvbn-match-repeat/"
description: "Data::Password::zxcvbn::Match::Repeat – match class for repetitions of other matches"
---

<p>Data::Password::zxcvbn::Match::Repeat – match class for repetitions of other matches</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>DESCRIPTION</h2>
<p>This class represents the guess that a certain substring of a password is a repetition of some other kind of match.</p> <h2>ATTRIBUTES</h2> <h3>&quot;repeat_count&quot;</h3>
<p>integer, how many time the &quot;&quot;base_token&quot;&quot; is repeated</p> <h3>&quot;base_token&quot;</h3>
<p>the match that is repeated; this will be an instance of some other &quot;Data::Password::zxcvbn::Match::*&quot; class</p> <h3>&quot;base_guesses&quot;</h3>
<p>the minimal estimate of the attempts needed to guess the &quot;&quot;base_token&quot;&quot;</p> <h3>&quot;base_matches&quot;</h3>
<p>the list of patterns that &quot;&quot;base_guesses&quot;&quot; is based on</p> <h2>METHODS</h2> <h3>&quot;make&quot;</h3>
<pre>  my @matches = @{ Data::Password::zxcvbn::Match::Repeat-&gt;make(
    $password, \%opts,
  ) };
</pre>
<p>Scans the $password for repeated substrings, then recursively analyses them like the main &quot;password_strength&quot; function would do:</p>

<pre>  password_strength($substring,\%opts);
</pre>
<p>&quot;&quot;base_guesses&quot;&quot; and &quot;&quot;base_matches&quot;&quot; come from that recursive call.</p> <h3>&quot;estimate_guesses&quot;</h3>
<p>The number of guesses is the &quot;&quot;base_guesses&quot;&quot; times the &quot;&quot;repeat_count&quot;&quot;.</p> <h3>&quot;feedback_warning&quot;</h3> <h3>&quot;feedback_suggestions&quot;</h3>
<p>This class suggests not to repeat substrings.</p> <h3>&quot;fields_for_json&quot;</h3>
<p>The JSON serialisation for matches of this class will contain &quot;token i j guesses guesses_log10 repeat_count base_guesses base_token base_matches&quot;.</p> <h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
