---
title: "DBIx::Class::EncodedColumn::Digest(3)"
name: "dbix-class-encodedcolumn-digest"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-encodedcolumn-digest/"
description: "DBIx::Class::EncodedColumn::Digest – Digest backend"
---

<p>DBIx::Class::EncodedColumn::Digest – Digest backend</p> <h2>SYNOPSYS</h2>
<pre>  #SHA-1 / hex encoding / generate check method
  __PACKAGE__-&gt;add_columns(
    'password' =&gt; {
      data_type   =&gt; 'CHAR',
      size        =&gt; 40 + 10,
      encode_column =&gt; 1,
      encode_class  =&gt; 'Digest',
      encode_args   =&gt; {
          algorithm   =&gt; 'SHA-1',
          format      =&gt; 'hex',
          salt_length =&gt; 10,
          charset     =&gt; 'utf-8',
      },
      encode_check_method =&gt; 'check_password',
  }
  #SHA-256 / base64 encoding / generate check method
  __PACKAGE__-&gt;add_columns(
    'password' =&gt; {
      data_type   =&gt; 'CHAR',
      size        =&gt; 40,
      encode_column =&gt; 1,
      encode_class  =&gt; 'Digest',
      encode_check_method =&gt; 'check_password',
      #no  encode_args necessary because these are the defaults ...
  }
</pre>  <h2>ACCEPTED ARGUMENTS</h2> <h3>format</h3>
<p>The encoding to use for the digest. Valid values are 'binary', 'hex', and 'base64'. Will default to 'base64' if not specified.</p> <h3>algorithm</h3>
<p>The digest algorithm to use for the digest. You may specify any valid Digest algorithm. Examples are MD5, SHA-1, Whirlpool etc. Will default to 'SHA-256' if not specified.</p>
<p>See Digest for supported digest algorithms.</p> <h3>salt_length</h3>
<p>If you would like to use randomly generated salts to encode values make sure this option is set to &gt; 0. Salts will be automatically generated at encode time and will be appended to the end of the digest. Please make sure that you remember to make sure that to expand the size of your db column to have enough space to store both the digest AND the salt. Please see list below for common digest lengths.</p> <h3>charset</h3>
<p>If the string is not restricted to ASCII, then you will need to specify a character set encoding.</p>
<p>See Encode for a list of encodings.</p> <h2>METHODS</h2> <h3>make_encode_sub $column_name, \%encode_args</h3>
<p>Returns a coderef that takes two arguments, a plaintext value and an optional salt and returns the encoded value with the salt appended to the end of the digest. If a salt is not provided and the salt_length option was greater than zero it will be randomly generated.</p> <h3>make_check_sub $column_name, \%encode_args</h3>
<p>Returns a coderef that takes the row object and a plaintext value and will return a boolean if the plaintext matches the encoded value. This is typically used for password authentication.</p> <h2>COMMON DIGEST LENGTHS</h2>
<pre>     CIPHER    | Binary | Base64 |  Hex
   ---------------------------------------
   | MD2       |   16   |   22   |  32  |
   | MD4       |   16   |   22   |  32  |
   | MD5       |   16   |   22   |  32  |
   | SHA-1     |   20   |   27   |  40  |
   | SHA-256   |   32   |   43   |  64  |
   | SHA-384   |   48   |   64   |  96  |
   | SHA-512   |   64   |   86   | 128  |
   | CRC-CCITT |    3   |    2   |   3  |
   | CRC-16    |    5   |    6   |   4  |
   | CRC-32    |   10   |   14   |   8  |
   | Adler-32  |    4   |    6   |   8  |
   | Whirlpool |   64   |   86   | 128  |
   | Haval-256 |   32   |   44   |  64  |
   ---------------------------------------
</pre> <h2>SEE ALSO</h2>
<p>DBIx::Class::EncodedColumn::Crypt::Eksblowfish::Bcrypt, DBIx::Class::EncodedColumn, Digest</p> <h2>AUTHOR</h2>
<p>Guillermo Roditi (groditi) &lt;groditi@cpan.org&gt;</p>
<p>Based on the Vienna WoC ToDo manager code by Matt S trout (mst)</p> <h2>CONTRIBUTORS</h2>
<p>See DBIx::Class::EncodedColumn</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
