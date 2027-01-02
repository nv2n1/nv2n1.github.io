---
title: "Crypt::URandom::Token(3)"
name: "crypt-urandom-token"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-urandom-token/"
description: "Crypt::URandom::Token – Generate secure strings for passwords, secrets and similar"
---

<p>Crypt::URandom::Token – Generate secure strings for passwords, secrets and similar</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::URandom::Token qw(urandom_token);
  # generates a 44-character alphanumeric token (default)
  my $token = urandom_token();
  # generate a 19 character lowercase alphanumeric password
  my $password = urandom_token(19, [a..z, 0..9]);
  # generate a 6 digit numeric pin
  my $pin = urandom_token(6, "0123456789");
  # Object usage:
  my $obj = Crypt::URandom::Token-&gt;new(
      length   =&gt; 44,
      alphabet =&gt; [ A..Z, a..z, 0..9 ],
  );
  my $token = $obj-&gt;get;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a secure way to generate a random token for passwords and similar using Crypt::URandom as the source of random bits.</p>
<p>By default, it generates a 44 character alphanumeric token with more than 256 bits of entropy. A custom alphabet with between 2 and 256 elements can be provided.</p>
<p>Modulo reduction and rejection sampling is used to prevent modulus bias. Keep in mind that bias will be introduced if duplicate elements are provided in the alphabet.</p> <h2>FUNCTIONS</h2> <h3>urandom_token</h3>
<pre>  my $token = urandom_token($length, $alphabet);
</pre>
<p>Returns a string of $length random characters from $alphabet.</p>
<p>If $length is not provided, it defaults to 44.</p>
<p>If $alphabet is not provided, it defaults to uppercase letters, lowercase letters, and digits. You can provide either a string of characters or an arrayref.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new token generator object. Accepts a hash or hashref with these parameters:</p>
<ul> <li>&quot;length&quot; - desired token length (defaults to 44)</li> <li>&quot;alphabet&quot; - the set of characters to use. Can be a string of characters or an array reference. Defaults to &quot;[ A..Z, a..z, 0..9 ]&quot;</li>
</ul> <h3>get</h3>
<p>Generates and returns a random token as a token, using the object attributes for length and alphabet.</p> <h2>AUTHOR</h2>
<p>Stig Palmquist &lt;stig@stig.io&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
