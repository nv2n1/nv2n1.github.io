---
title: "Mail::DKIM::PrivateKey(3)"
name: "mail-dkim-privatekey"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-privatekey/"
description: "Mail::DKIM::PrivateKey – a private key loaded in memory for DKIM signing"
---

<p>Mail::DKIM::PrivateKey – a private key loaded in memory for DKIM signing</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>SYNOPSIS</h2>
<pre><code> my $key1 = Mail::DKIM::PrivateKey-&gt;load(
               File =&gt; '/path/to/private.key');
 my $key2 = Mail::DKIM::PrivateKey-&gt;load(
               Data =&gt; $base64);
 # use the loaded key in a DKIM signing object
 my $dkim = Mail::DKIM::Signer-&gt;new(
               Key =&gt; $key2,
             );</code></pre><h2>CONSTRUCTOR</h2> <h3><b>load()</b> - loads a private key into memory</h3>
<pre> my $key1 = Mail::DKIM::PrivateKey-&gt;load(
               File =&gt; '/path/to/private.key');
</pre>
<p>Loads the Base64-encoded key from the specified file.</p>

<pre>  my $key2 = Mail::DKIM::PrivateKey-&gt;load(Data =&gt; $base64);
</pre>
<p>Loads the Base64-encoded key from a string already in memory.</p>

<pre>  my $key3 = Mail::DKIM::PrivateKey-&gt;load(Cork =&gt; $openssl_object);
</pre>
<p>Creates a Mail::DKIM::PrivateKey wrapper object for the given OpenSSL key object. The key object should be of type Crypt::OpenSSL::RSA.</p> <h2>METHODS</h2> <h3><b>cork()</b> - access the underlying OpenSSL key object</h3>
<pre>  $openssl_object = $key-&gt;cork;
</pre>
<p>The returned object is of type Crypt::OpenSSL::RSA.</p> <h3><b>sign_digest()</b></h3>
<p>Cryptographically sign the given message digest.</p>

<pre>  $key-&gt;sign_digest('SHA-1', sha1('my message text'));
</pre>
<p>The first parameter is the name of the digest: one of &quot;SHA-1&quot;, &quot;SHA-256&quot;.</p>
<p>The second parameter is the message digest as a binary string.</p>
<p>The result should be the signed digest as a binary string.</p>
<p>1;</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
