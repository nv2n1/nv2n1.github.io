---
title: "Data::Password::zxcvbn::MatchList(3)"
name: "data-password-zxcvbn-matchlist"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-password-zxcvbn-matchlist/"
description: "Data::Password::zxcvbn::MatchList – a collection of matches for a password"
---

<p>Data::Password::zxcvbn::MatchList – a collection of matches for a password</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Password::zxcvbn::MatchList;
  my $list = Data::Password::zxcvbn::MatchList-&gt;omnimatch($password)
              -&gt;most_guessable_match_list;</code></pre><h2>DESCRIPTION</h2>
<p>zxcvbn estimates the strength of a password by guessing which way a generic password cracker would produce it, and then guessing after how many tries it would produce it.</p>
<p>This class represents a list of guesses (&quot;matches&quot;), covering different substrings of a password.</p> <h2>ATTRIBUTES</h2> <h3>&quot;password&quot;</h3>
<p>Required string, the password this list is about.</p> <h3>&quot;matches&quot;</h3>
<p>Arrayref, the actual list of matches.</p> <h3>&quot;guesses&quot;</h3>
<p>The estimated number of attempts that a generic password cracker would need to guess the whole &quot;password&quot;. This will be set for objects returned by &quot;&quot;most_guessable_match_list&quot;&quot;, not for those returned by &quot;&quot;omnimatch&quot;&quot;.</p> <h2>METHODS</h2> <h3>&quot;omnimatch&quot;</h3>
<pre>  my $match_list = Data::Password::zxcvbn::MatchList-&gt;omnimatch($password,\%opts);
</pre>
<p>Main constructor (the name comes from the original JS implementation). Calls &quot;-&gt;make($password,\%opts)&quot; on all the &quot;Data::Password::zxcvbn::Match::*&quot; classes (or the ones in &quot;@{$opts{modules}}&quot;), combines all the matches, and returns a &quot;MatchList&quot; holding them.</p> <h3>&quot;most_guessable_match_list&quot;</h3>
<pre>  my $minimal_list = $match_list-&gt;most_guessable_match_list;
</pre>
<p>This method extracts, from the &quot;matches&quot; of the invocant, a list of non-overlapping matches with minimum guesses. That list should represent the way that a generic password cracker would guess the &quot;password&quot;, and as such is the one that the main function will use.</p> <h3>&quot;guesses_log10&quot;</h3>
<p>The logarithm in base 10 of &quot;&quot;guesses&quot;&quot;.</p> <h3>&quot;score&quot;</h3>
<pre>  my $score = $match_list-&gt;score;
</pre>
<p>Returns an integer from 0-4 (useful for implementing a strength bar). See &quot;Data::Password::zxcvbn::TimeEstimate::guesses_to_score&quot;.</p> <h3>&quot;get_feedback&quot;</h3>
<pre>  my %feedback = %{ $match_list-&gt;get_feedback };
  my %feedback = %{ $match_list-&gt;get_feedback($max_score_for_feedback) };
</pre>
<p>If there's no matches, returns the result of &quot;&quot;feedback_for_no_matches&quot;&quot;.</p>
<p>If the match list &quot;score&quot; is above $max_score_for_feedback (default 2), returns the result of &quot;&quot;feedback_above_threshold&quot;&quot;.</p>
<p>Otherwise, collects all the feedback from the &quot;matches&quot;, and returns it, merged with the result of &quot;&quot;feedback_below_threshold&quot;&quot; (suggestions are appended, but the warning from the matches takes precendence).</p> <h3>&quot;feedback_for_no_matches&quot;</h3>
<p>Returns a feedback for when the password didn't match any of our heuristics. It contains no warning, and some simple common suggestions.</p> <h3>&quot;feedback_above_threshold&quot;</h3>
<p>Returns a feedback for when the password scored above the threshold passed to &quot;&quot;get_feedback&quot;&quot; (i.e. the password is &quot;good&quot;). It's an empty feedback.</p> <h3>&quot;feedback_below_threshold&quot;</h3>
<p>Returns a feedback for when the password scored below the threshold passed to &quot;&quot;get_feedback&quot;&quot; (i.e. the password is &quot;bad&quot;). It suggests to add some words.</p> <h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
