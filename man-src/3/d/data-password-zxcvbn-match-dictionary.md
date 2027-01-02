---
title: "Data::Password::zxcvbn::Match::Dictionary(3)"
name: "data-password-zxcvbn-match-dictionary"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-password-zxcvbn-match-dictionary/"
description: "Data::Password::zxcvbn::Match::Dictionary – match class for words in passwords"
---

<p>Data::Password::zxcvbn::Match::Dictionary – match class for words in passwords</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>DESCRIPTION</h2>
<p>This class represents the guess that a certain substring of a password can be guessed by going through a dictionary.</p> <h2>ATTRIBUTES</h2> <h3>&quot;reversed&quot;</h3>
<p>Boolean, true if the token appears to be a dictionary word that's been reversed (i.e. last letter first)</p> <h3>&quot;substitutions&quot;</h3>
<p>Hashref representing the characters that need to be substituted to make the token match a dictionary work (e.g. if the token is &quot;s!mpl3&quot;, this hash would be &quot;{ '!' =&gt; 'i', '3' =&gt; 'e' }&quot;).</p> <h3>&quot;rank&quot;</h3>
<p>Number, indicating how common the dictionary word is. 1 means &quot;most common&quot;.</p> <h3>&quot;dictionary_name&quot;</h3>
<p>String, the name of the dictionary that the word was found in. Usually one of:</p>
<ul> <li>&quot;english_wikipedia&quot; <p>words extracted from a dump of the English edition of Wikipedia</p> </li> <li>&quot;male_names&quot;, &quot;female_names&quot;, &quot;surnames&quot; <p>common names from the 1990 US census</p> </li> <li>&quot;passwords&quot; <p>most common passwords, extracted from the &quot;xato&quot; password dump</p> </li> <li>&quot;us_tv_and_film&quot; <p>words from a 2006 Wiktionary word frequency study over American television and movies</p> </li>
</ul> <h2>METHODS</h2> <h3>&quot;l33t&quot;</h3>
<p>Returns true if the token had any &quot;substitutions&quot; (i.e. it was written in &quot;l33t-speak&quot;)</p> <h3>&quot;make&quot;</h3>
<pre>  my @matches = @{ Data::Password::zxcvbn::Match::Dictionary-&gt;make(
    $password,
    { # these are the defaults
      ranked_dictionaries =&gt; \%Data::Password::zxcvbn::RankedDictionaries::ranked_dictionaries,
      l33t_table =&gt; \%Data::Password::zxcvbn::Match::Dictionary::l33t_table,
    },
  ) };
</pre>
<p>Scans the $password for substrings that match words in the &quot;ranked_dictionaries&quot;, possibly reversed, possibly with substitutions from the &quot;l33t_table&quot;.</p>
<p>The &quot;ranked_dictionaries&quot; should look like:</p>

<pre>  { some_dictionary_name =&gt; { 'word' =&gt; 156, 'another' =&gt; 13, ... },
    ... }
</pre>
<p>(i.e. a hash of dictionaries, each mapping words to their frequency rank) and the &quot;l33t_table&quot; should look like:</p>

<pre>  { a =&gt; [ '4', '@' ], ... }
</pre>
<p>(i.e. a hash mapping characters to arrays of other characters)</p> <h3>&quot;estimate_guesses&quot;</h3>
<p>The number of guesses is the product of the rank of the word, how many case combinations match it, how many substitutions were used, doubled if the token is reversed.</p> <h3>&quot;does_word_start_upper&quot;</h3> <h3>&quot;does_word_end_upper&quot;</h3> <h3>&quot;is_word_all_not_upper&quot;</h3> <h3>&quot;is_word_all_not_lower&quot;</h3> <h3>&quot;is_word_all_upper&quot;</h3>
<pre>  if ($self-&gt;does_word_start_upper($word)) { ... }
</pre>
<p>These are mainly for sub-classes, to use in &quot;&quot;feedback_warning&quot;&quot; and &quot;&quot;feedback_suggestions&quot;&quot;.</p> <h3>&quot;feedback_warning&quot;</h3> <h3>&quot;feedback_suggestions&quot;</h3>
<p>This class suggests not using common words or passwords, especially on their own. It also suggests that capitalisation, &quot;special characters&quot; substitutions, and writing things backwards are not very useful.</p> <h3>&quot;fields_for_json&quot;</h3>
<p>The JSON serialisation for matches of this class will contain &quot;token i j guesses guesses_log10 dictionary_name reversed rank substitutions&quot;.</p> <h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
