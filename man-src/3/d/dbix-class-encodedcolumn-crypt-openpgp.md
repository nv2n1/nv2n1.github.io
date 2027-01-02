---
title: "DBIx::Class::EncodedColumn::Crypt::OpenPGP(3)"
name: "dbix-class-encodedcolumn-crypt-openpgp"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-encodedcolumn-crypt-openpgp/"
description: "DBIx::Class::EncodedColumn::Crypt::OpenPGP – Encrypt columns using Crypt::OpenPGP"
---

<p>DBIx::Class::EncodedColumn::Crypt::OpenPGP – Encrypt columns using Crypt::OpenPGP</p> <h2>SYNOPSIS</h2>
<pre><code>  __PACKAGE__-&gt;add_columns(
    'secret_data' =&gt; {
        data_type =&gt; 'TEXT',
        encode_column =&gt; 1,
        encode_class  =&gt; 'Crypt::OpenPGP',
        encode_args   =&gt; { 
            recipient =&gt; '7BEF6294',
        },
        encode_check_method =&gt; 'decrypt_data',
 };
 my $row = $schema-&gt;resultset('EncryptedClass')
                -&gt;create({ secret_data =&gt; 'This is secret' });
 is(
    $row-&gt;decrypt_data('Private Key Passphrase'),
        'This is secret',
        'PGP/GPG Encryption works!'
 );</code></pre><h2>DESCRIPTION</h2>
<p>This is a conduit to working with Crypt::OpenPGP, so that you can encrypt data in your database using gpg. Currently this module only handles encrypting but it may add signing of columns in the future</p> <h2>CONFIGURATION</h2>
<p>In the column definition, specify the &quot;encode_args&quot; hash as listed in the synopsis. The &quot;recipient&quot; is required if doing key exchange encryption, or if you want to use symmetric key encryption using a passphrase you can specify a &quot;passphrase&quot; option:</p>

<pre> encode_args =&gt; { passphrase =&gt; &quot;Shared Secret&quot; }
</pre>
<p>If you have a separate path to your public and private key ring file, or if you have alternative Crypt::OpenPGP configuration, you can specify the constructor args using the &quot;pgp_args&quot; configuration key:</p>

<pre>    encode_args =&gt; {
        pgp_args =&gt; {
            SecRing =&gt; &quot;$FindBin::Bin/var/secring.gpg&quot;,
            PubRing =&gt; &quot;$FindBin::Bin/var/pubring.gpg&quot;,
        }
    }
</pre>
<p>The included tests cover good usage, and it is advised to briefly browse through them.</p>
<p>Also, remember to keep your private keys secure!</p> <h2>AUTHOR</h2>
<p>J. Shirley &lt;cpan@coldhardcode.com&gt;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
