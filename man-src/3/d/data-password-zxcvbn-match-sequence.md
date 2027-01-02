---
title: "Data::Password::zxcvbn::Match::Sequence(3)"
name: "data-password-zxcvbn-match-sequence"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-password-zxcvbn-match-sequence/"
description: "Data::Password::zxcvbn::Match::Sequence – match class for sequences of uniformly-spaced codepoints"
---

<p>Data::Password::zxcvbn::Match::Sequence – match class for sequences of uniformly-spaced codepoints</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>DESCRIPTION</h2>
<p>This class represents the guess that a certain substring of a password, consisting of uniformly-spaced codepoints, is easy to guess.</p> <h2>ATTRIBUTES</h2> <h3>&quot;ascending&quot;</h3>
<p>Boolean, true if the sequence starts at a lower codepoint and ends at a higher one (e.g. &quot;acegi&quot; is ascending, 86420 is not).</p> <h2>METHODS</h2> <h3>&quot;estimate_guesses&quot;</h3>
<p>The number of guesses is <i>linear</i> with the length of the sequence. Descending sequences get a higher estimate, sequences that start at obvious points (e.g. &quot;A&quot; or 1) get lower estimates.</p> <h3>&quot;feedback_warning&quot;</h3> <h3>&quot;feedback_suggestions&quot;</h3>
<p>This class suggests not using sequences.</p> <h3>&quot;make&quot;</h3>
<pre>  my @matches = @{ Data::Password::zxcvbn::Match::Sequence-&gt;make(
    $password,
  ) };
</pre>
<p>Scans the $password for sequences of characters whose codepoints increase or decrease by a constant.</p> <h3>&quot;fields_for_json&quot;</h3>
<p>The JSON serialisation for matches of this class will contain &quot;token i j guesses guesses_log10 ascending&quot;.</p> <h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
