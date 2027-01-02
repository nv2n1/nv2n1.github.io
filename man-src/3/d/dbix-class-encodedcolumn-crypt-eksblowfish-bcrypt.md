---
title: "DBIx::Class::EncodedColumn::Crypt::Eksblowfish::Bcrypt(3)"
name: "dbix-class-encodedcolumn-crypt-eksblowfish-bcrypt"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-encodedcolumn-crypt-eksblowfish-bcrypt/"
description: "DBIx::Class::EncodedColumn::Crypt::Eksblowfish::Bcrypt – Eksblowfish bcrypt backend"
---

<p>DBIx::Class::EncodedColumn::Crypt::Eksblowfish::Bcrypt – Eksblowfish bcrypt backend</p> <h2>SYNOPSYS</h2>
<pre>  #Eksblowfish bcrypt / cost of 8/ no key_nul / generate check method
  __PACKAGE__-&gt;add_columns(
    'password' =&gt; {
      data_type =&gt; 'CHAR',
      size      =&gt; 59,
      encode_column =&gt; 1,
      encode_class  =&gt; 'Crypt::Eksblowfish::Bcrypt',
      encode_args   =&gt; { key_nul =&gt; 0, cost =&gt; 8 },
      encode_check_method =&gt; 'check_password',
  }
</pre>  <h2>ACCEPTED ARGUMENTS</h2> <h3>key_nul =&gt; [01]</h3>
<p>Defaults to true.</p>
<p>From the Crypt::Eksblowfish::Bcrypt docs</p>

<pre>    Boolean: whether to append a NUL to the password before using it as a key.
    The algorithm as originally devised does not do this, but it was later
    modified to do it. The version that does append NUL is to be preferred;
    not doing so is supported only for backward compatibility.
</pre> <h3>cost =&gt; \d\d?</h3>
<p>A single or double digit non-negative integer representing the cost of the hash function. Defaults to 8.</p> <h2>METHODS</h2> <h3>make_encode_sub $column_name, \%encode_args</h3>
<p>Returns a coderef that accepts a plaintext value and returns an encoded value</p> <h3>make_check_sub $column_name, \%encode_args</h3>
<p>Returns a coderef that when given the row object and a plaintext value will return a boolean if the plaintext matches the encoded value. This is typically used for password authentication.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::EncodedColumn::Digest, DBIx::Class::EncodedColumn, Crypt::Eksblowfish::Bcrypt</p> <h2>AUTHOR</h2>
<p>Guillermo Roditi (groditi) &lt;groditi@cpan.org&gt;</p>
<p>Based on the Vienna WoC ToDo manager code by Matt S trout (mst)</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
