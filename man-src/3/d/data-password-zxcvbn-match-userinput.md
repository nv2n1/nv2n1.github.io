---
title: "Data::Password::zxcvbn::Match::UserInput(3)"
name: "data-password-zxcvbn-match-userinput"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-password-zxcvbn-match-userinput/"
description: "Data::Password::zxcvbn::Match::UserInput – match class for words that match other user-supplied information"
---

<p>Data::Password::zxcvbn::Match::UserInput – match class for words that match other user-supplied information</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>DESCRIPTION</h2>
<p>This class represents the guess that a certain substring of a password can be guessed by using other pieces of information related to the user: their account name, real name, location, &amp;c.</p>
<p>This is a subclass of &quot;Data::Password::zxcvbn::Match::Dictionary&quot;.</p> <h2>METHODS</h2> <h3>&quot;make&quot;</h3>
<pre>  my @matches = @{ Data::Password::zxcvbn::Match::UserInput-&gt;make(
    $password,
    {
      user_input =&gt; \%user_input,
      # this is the default
      l33t_table =&gt; \%Data::Password::zxcvbn::Match::Dictionary::l33t_table,
    },
  ) };
</pre>
<p>The %user_input hash should be a simple hash mapping field names to strings. It will be converted into a set of dictionaries, one per key, containing words extracted from the strings. For example</p>

<pre> { name =&gt; 'Some One', address =&gt; '123 Place Street' }
</pre>
<p>will become:</p>

<pre> { name =&gt; { Some =&gt; 1, One =&gt; 1 },
   address =&gt; { 123 =&gt; 1, Place =&gt; 1, Street =&gt; 1 } }
</pre>
<p>All words get rank 1 because they're obvious guesses from a cracker's point of view.</p>
<p>The rest of the logic is the same as for &quot;Dictionary&quot;.</p> <h3>&quot;feedback_warning&quot;</h3>
<p>The warnings for this class are very similar to those for &quot;Dictionary&quot;, but they explicitly mention the field name. Warnings look like:</p>

<pre> ['The value of the [_1] field is easy to guess','address']
</pre>
<p>so your localisation library can translate the warning and the field name separately.</p> <h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
