---
title: "Crypt::RC4(3)"
name: "crypt-rc4"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-rc4/"
description: "Crypt::RC4 – Perl implementation of the RC4 encryption algorithm"
---

<p>Crypt::RC4 – Perl implementation of the RC4 encryption algorithm</p> <h2>SYNOPSIS</h2>
<pre><code># Functional Style
use Crypt::RC4;
$encrypted = RC4( $passphrase, $plaintext );
$decrypt = RC4( $passphrase, $encrypted );
# OO Style
use Crypt::RC4;
$ref = Crypt::RC4-&gt;new( $passphrase );
$encrypted = $ref-&gt;RC4( $plaintext );
  $ref2 = Crypt::RC4-&gt;new( $passphrase );
  $decrypted = $ref2-&gt;RC4( $encrypted );</code></pre><p># process an entire file, one line at a time # (Warning: Encrypted file leaks line lengths.) $ref3 = Crypt::RC4-&gt;new( $passphrase ); while (&lt;FILE&gt;) { chomp; print $ref3-&gt;RC4($_), "\n"; }</p><h2>DESCRIPTION</h2>
<p>A simple implementation of the RC4 algorithm, developed by RSA Security, Inc. Here is the description from RSA's website:</p>
<p>RC4 is a stream cipher designed by Rivest for RSA Data Security (now RSA Security). It is a variable key-size stream cipher with byte-oriented operations. The algorithm is based on the use of a random permutation. Analysis shows that the period of the cipher is overwhelmingly likely to be greater than 10100. Eight to sixteen machine operations are required per output byte, and the cipher can be expected to run very quickly in software. Independent analysts have scrutinized the algorithm and it is considered secure.</p>
<p>Based substantially on the &quot;RC4 in 3 lines of perl&quot; found at http://www.cypherspace.org</p>
<p>A major bug in v1.0 was fixed by David Hook (dgh@wumpus.com.au). Thanks, David.</p> <h2>AUTHOR</h2>
<p>Kurt Kincaid (sifukurt@yahoo.com) Ronald Rivest for RSA Security, Inc.</p> <h2>BUGS</h2>
<p>Disclaimer: Strictly speaking, this module uses the &quot;alleged&quot; RC4 algorithm. The Algorithm known as &quot;RC4&quot; is a trademark of RSA Security Inc., and this document makes no claims one way or another that this is the correct algorithm, and further, make no claims about the quality of the source code nor any licensing requirements for commercial use.</p>
<p>There's nothing preventing you from using this module in an insecure way which leaks information. For example, encrypting multilple messages with the same passphrase may allow an attacker to decode all of them with little effort, even though they'll appear to be secured. If serious crypto is your goal, be careful. Be very careful.</p>
<p>It's a pure-Perl implementation, so that rating of &quot;Eight to sixteen machine operations&quot; is good for nothing but a good laugh. If encryption and decryption are a bottleneck for you, please re-write this module to use native code wherever practical.</p> <h2>LICENSE</h2>
<p>This is free software and may be modified and/or redistributed under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>perl, &lt;http://www.cypherspace.org&gt;, &lt;http://www.rsasecurity.com&gt;, &lt;http://www.achtung.com/crypto/rc4.html&gt;, &lt;http://www.columbia.edu/~ariel/ssleay/rrc4.html&gt;</p>
