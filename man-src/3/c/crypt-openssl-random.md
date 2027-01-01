---
title: "Crypt::OpenSSL::Random(3)"
name: "crypt-openssl-random"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-openssl-random/"
description: "Crypt::OpenSSL::Random – OpenSSL/LibreSSL pseudo-random number generator access"
---

<p>Crypt::OpenSSL::Random – OpenSSL/LibreSSL pseudo-random number generator access</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::OpenSSL::Random;
  Crypt::OpenSSL::Random::random_seed($good_random_data);
  Crypt::OpenSSL::Random::random_egd("/tmp/entropy");
  Crypt::OpenSSL::Random::random_status() or
    die "Unable to sufficiently seed the random number generator".
  my $ten_good_random_bytes = Crypt::OpenSSL::Random::random_bytes(10);
  my $ten_ok_random_bytes = Crypt::OpenSSL::Random::random_pseudo_bytes(10);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Crypt::OpenSSL::Random&quot; provides the ability to seed and query the <b>OpenSSL</b> and <b>LibreSSL</b> library's pseudo-random number generators.</p>
<p>Note: On <b>LibreSSL</b> random_egd() is not defined.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>Static Methods</h2>
<dl> 
<dt>random_bytes (IV num_bytes)</dt> 
<dd>This function, returns a specified number of cryptographically strong pseudo-random bytes from the PRNG. If the PRNG has not been seeded with enough randomness to ensure an unpredictable byte sequence, then a false value is returned.</dd> 
<dt>random_pseudo_bytes (IV num_bytes)</dt> 
<dd>This function, is similar to &quot;random_bytes&quot;, but the resulting sequence of bytes are not necessarily unpredictable. They can be used for non-cryptographic purposes and for certain purposes in cryptographic protocols, but usually not for key generation etc.</dd> 
<dt>random_seed (PV random_bytes_string)</dt> 
<dd>This function seeds the PRNG with a supplied string of bytes. It returns true if the PRNG has sufficient seeding. Note: calling this function with non-random bytes is of limited value at best!</dd> 
<dt>random_egd (PV egd_string)</dt> 
<dd>This function seeds the PRNG with data from the specified entropy gathering daemon. Returns the number of bytes read from the daemon on success, or -1 if not enough bytes were read, or if the connection to the daemon failed. <p>&quot;libressl&quot; considers this function insecure, so with libressl or an openssl with no-egd this function does not exist.</p> </dd> 
<dt>random_status ()</dt> 
<dd>This function returns 1 if the PRNG has sufficient seeding. or 0 if not.</dd>
</dl> <h2>BUGS</h2>
<p>Because of the internal workings of OpenSSL's random library, the pseudo-random number generator (PRNG) accessed by Crypt::OpenSSL::Random will be different than the one accessed by any other perl module. Hence, to use a module such as Crypt::OpenSSL::Random, you will need to seed the PRNG used there from one used here. This class is still advantageous, however, as it centralizes other methods, such as &quot;random_egd&quot;, in one place.</p> <h2>AUTHOR</h2>
<p>Ian Robertson, &quot;iroberts@cpan.com&quot;</p>
<p>Now maintained by Reini Urban, &quot;rurban@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This module is available under the same licences as perl, the Artistic license and the GPL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-rand/">rand</a></b>(3), <b><a href="/docs/linux/man/3-rand_add/">RAND_add</a></b>(3), <b><a href="/docs/linux/man/3-rand_egd/">RAND_egd</a></b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3).</p>
