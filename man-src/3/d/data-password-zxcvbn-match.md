---
title: "Data::Password::zxcvbn::Match(3)"
name: "data-password-zxcvbn-match"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-password-zxcvbn-match/"
description: "Data::Password::zxcvbn::Match – role for match objects"
---

<p>Data::Password::zxcvbn::Match – role for match objects</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Password::Match::Something;
  use Moo;
  with 'Data::Password::zxcvbn::Match';
  has some_info =&gt; (is=&gt;'ro');
  sub make {
    my ($class, $password) = @_;
    return [ $class-&gt;new({
      token =&gt; some_substring_of($password),
      i =&gt; position_of_first_char($token,$password),
      j =&gt; position_of_last_char($token,$password),
      some_info =&gt; whatever_needed(),
    }) ];
  }
  sub estimate_guesses {
    my ($self) = @_;
    return $self-&gt;some_complexity_estimate();
  }
  sub feedback_warning { 'this is a bad idea' }
  sub feedback_suggestions { return [ 'do something else' ] }
  1;</code></pre><h2>DESCRIPTION</h2>
<p>zxcvbn estimates the strength of a password by guessing which way a generic password cracker would produce it, and then guessing after how many tries it would produce it.</p>
<p>This role provides the basic behaviour and interface for the classes that implement that guessing.</p> <h2>ATTRIBUTES</h2> <h3>&quot;token&quot;</h3>
<p>Required string: the portion of the password that this object matches. For example, if your class represents &quot;sequences of digits&quot;, an instance made from the password &quot;abc1234def&quot; would have &quot;token =&gt; '1234'&quot;.</p> <h3>&quot;i&quot;, &quot;j&quot;</h3>
<p>Required integers: the indices of the first and last character of &quot;token&quot; in the password. For the example above, we would have &quot;i =&gt; 3, j =&gt; 6&quot;.</p> <h3>&quot;guesses&quot;</h3>
<p>The estimated number of attempts that a generic password cracker would need to guess the particular &quot;token&quot;. The value for this attribute is generated on demand by calling &quot;&quot;estimate_guesses&quot;&quot;.</p> <h2>REQUIRED METHODS</h2> <h3>&quot;make&quot;</h3>
<pre>  sub make {
    my ($class, $password) = @_;
    return [ $class-&gt;new(\%something), ... ];
  }
</pre>
<p>This factory method should return a <i>sorted</i> arrayref of instances, one for each substring of the $password that could be generated / guessed with the logic that your class represents.</p> <h3>&quot;estimate_guesses&quot;</h3>
<pre>  sub estimate_guesses {
    my ($self) = @_;
    return $self-&gt;some_complexity_estimate();
  }
</pre>
<p>This method should return an integer, representing an estimate of the number of attempts that a generic password cracker would need to guess the particular &quot;token&quot; <i>within the logic that your class</i> <i>represents</i>. For example, if your class represents &quot;sequences of digits&quot;, you could hypothesise that the cracker would go in order from 1, so you'd write:</p>

<pre>  sub estimate_guesses { return 0 + shift-&gt;token }
</pre> <h3>&quot;feedback_warning&quot;</h3>
<p>This method should return a string (possibly empty), or an arrayref &quot;[$string,@values]&quot; suitable for localisation. The returned value should explain what's wrong, e.g. 'this is a top-10 common password'.</p> <h3>&quot;feedback_suggestions&quot;</h3>
<p>This method should return a possibly-empty array of suggestions to help choose a less guessable password. e.g. 'Add another word or two'; again, elements can be strings or arrayrefs for localisation.</p> <h2>METHODS</h2> <h3>&quot;compare&quot;</h3>
<pre>  $match1 &lt;=&gt; $match2
  $match1 cmp $match2
</pre>
<p>The comparison operators are overloaded to sort by &quot;&quot;i&quot;&quot; and &quot;&quot;j&quot;&quot;, so a sorted list of matches will cover the password from left to right.</p> <h3>&quot;guesses_log10&quot;</h3>
<p>The logarithm in base 10 of &quot;&quot;guesses&quot;&quot;.</p> <h3>&quot;guesses_for_password&quot;</h3>
<pre>  my $guesses = $match-&gt;guesses_for_password($password);
</pre>
<p>This method will return the same value as &quot;&quot;guesses&quot;&quot;, or some minimum number of guesses, whichever is higher.</p>
<p>This is to make sure that all match have a measurable impact on the estimation of the total complexity.</p> <h3>&quot;get_feedback&quot;</h3>
<pre>  my %feedback = %{ $match-&gt;get_feedback($is_sole_match) };
</pre>
<p>Returns a hashref, with verbal feedback to help choose better passwords. The hash contains:</p>
<ul> <li>&quot;warning&quot; <p>string (or arrayref for localisation), produced by calling &quot;&quot;feedback_warning&quot;&quot;</p> </li> <li>&quot;suggestions&quot; <p>arrayref of strings (or arrayrefs for localisation), produced by calling &quot;&quot;feedback_suggestions&quot;&quot;.</p> </li>
</ul> <h3>&quot;TO_JSON&quot;</h3> <h3>&quot;fields_for_json&quot;</h3>
<p>Matches can be serialised to JSON. The serialisation will be a dictionary with all the fields returned by &quot;&quot;fields_for_json&quot;&quot;. By default, it will contain &quot;token i j guesses guesses_log10&quot;.</p> <h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
