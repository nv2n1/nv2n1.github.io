---
title: "Data::Password::zxcvbn::Match::Date(3)"
name: "data-password-zxcvbn-match-date"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-password-zxcvbn-match-date/"
description: "Data::Password::zxcvbn::Match::Date – match class for digit sequences that look like dates"
---

<p>Data::Password::zxcvbn::Match::Date – match class for digit sequences that look like dates</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>DESCRIPTION</h2>
<p>This class represents the guess that a certain substring of a password, consisting of digits and maybe separators, can be guessed by scanning dates in the recent past (like birthdays, or recent events).</p> <h2>ATTRIBUTES</h2> <h3>&quot;year&quot;</h3>
<p>Integer, the year extracted from the token.</p> <h3>&quot;separator&quot;</h3>
<p>String, possibly empty: the separator used between digits in the token.</p> <h2>METHODS</h2> <h3>&quot;estimate_guesses&quot;</h3>
<p>The number of guesses is the number of days between the extracted &quot;year&quot; and a reference year (currently 2017), multiplied by the possible separators.</p> <h3>&quot;make&quot;</h3>
<pre>  my @matches = @{ Data::Password::zxcvbn::Match::Date-&gt;make(
    $password,
  ) };
</pre>
<p>Scans the $password for sequences of digits and separators that look like dates. Some examples:</p>
<ul> <li>1/1/91</li> <li>1191</li> <li>1991-01-01</li> <li>910101</li>
</ul> <h3>&quot;feedback_warning&quot;</h3> <h3>&quot;feedback_suggestions&quot;</h3>
<p>This class suggests not using dates.</p> <h3>&quot;fields_for_json&quot;</h3>
<p>The JSON serialisation for matches of this class will contain &quot;token i j guesses guesses_log10 year separator&quot;.</p> <h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
