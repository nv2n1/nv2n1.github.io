---
title: "Data::Password::zxcvbn::Match::Spatial(3)"
name: "data-password-zxcvbn-match-spatial"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-password-zxcvbn-match-spatial/"
description: "Data::Password::zxcvbn::Match::Spatial – match class for sequences of nearby keys"
---

<p>Data::Password::zxcvbn::Match::Spatial – match class for sequences of nearby keys</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>DESCRIPTION</h2>
<p>This class represents the guess that a certain substring of a password can be obtained by moving a finger in a continuous line on a keyboard.</p> <h2>ATTRIBUTES</h2> <h3>&quot;graph_name&quot;</h3>
<p>The name of the keyboard / adjacency graph used for this match</p> <h3>&quot;graph_meta&quot;</h3>
<p>Hashref, spatial information about the graph:</p>
<ul> <li>&quot;starting_positions&quot; <p>the number of keys in the keyboard, or starting nodes in the graph</p> </li> <li>&quot;average_degree&quot; <p>the average number of neighbouring keys, or average out-degree of the graph</p> </li>
</ul> <h3>&quot;shifted_count&quot;</h3>
<p>How many of the keys need to be &quot;shifted&quot; to produce the token</p> <h3>&quot;turns&quot;</h3>
<p>How many times the finger must have changed direction to produce the token</p> <h2>METHODS</h2> <h3>&quot;estimate_guesses&quot;</h3>
<p>The number of guesses grows super-linearly with the length of the pattern, the number of &quot;turns&quot;, and the amount of shifted keys.</p> <h3>&quot;make&quot;</h3>
<pre>  my @matches = @{ Data::Password::zxcvbn::Match::Spatial-&gt;make(
    $password,
    { # this is the default
      graphs =&gt; \%Data::Password::zxcvbn::AdjacencyGraph::graphs,
    },
  ) };
</pre>
<p>Scans the $password for substrings that can be produced by typing on the keyboards described by the &quot;graphs&quot;.</p>
<p>The data structure needed for &quot;graphs&quot; is a bit complicated; look at the &quot;build-keyboard-adjacency-graphs&quot; script in the distribution's repository &lt;https://bitbucket.org/broadbean/p5-data-password-zxcvbn/src/master/maint/build-keyboard-adjacency-graphs&gt;.</p> <h3>&quot;feedback_warning&quot;</h3> <h3>&quot;feedback_suggestions&quot;</h3>
<p>This class suggests that short keyboard patterns are easy to guess, and to use longer and less straight ones.</p> <h3>&quot;fields_for_json&quot;</h3>
<p>The JSON serialisation for matches of this class will contain &quot;token i j guesses guesses_log10 graph_name shifted_count turns&quot;.</p> <h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
