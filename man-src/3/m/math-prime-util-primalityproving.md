---
title: "Math::Prime::Util::PrimalityProving(3)"
name: "math-prime-util-primalityproving"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-prime-util-primalityproving/"
description: "Math::Prime::Util::PrimalityProving – Primality proofs and certificates"
---

<p>Math::Prime::Util::PrimalityProving – Primality proofs and certificates</p> <h2>VERSION</h2>
<p>Version 0.74</p>  <h2>DESCRIPTION</h2>
<p>Routines to support primality proofs and certificate verification.</p> <h2>FUNCTIONS</h2> <h3>primality_proof_lucas</h3>
<p>Given a positive number &quot;n&quot; as input, performs a full factorization of &quot;n-1&quot;, then attempts a Lucas test on the result. A Pratt-style certificate is returned. Note that if the input is composite, this will take a <b>very</b> long time to return.</p> <h3>primality_proof_bls75</h3>
<p>Given a positive number &quot;n&quot; as input, performs a partial factorization of &quot;n-1&quot;, then attempts a proof using theorem 5 of Brillhart, Lehmer, and Selfridge's 1975 paper. This can take a long time to return if given a composite, though it should not be anywhere near as long as the Lucas test.</p> <h3>convert_array_cert_to_string</h3>
<p>Takes as input a Perl structure certificate, used by Math::Prime::Util from version 0.26 through 0.29, and converts it to a multi-line text certificate starting with &quot;[MPU - Primality Certificate]&quot;. This is the new format produced and processed by Math::Prime::Util, Math::Prime::Util::GMP, and associated tools.</p> <h3>verify_cert</h3>
<p>Takes a MPU primality certificate and verifies that it does prove the primality of the number it represents (the N after the &quot;Proof for:&quot; line). For backwards compatibility, if given an old-style Perl structure, it will be converted then verified.</p>
<p>The return value will be 0 (failed to verify) or 1 (verified). A result of 0 does <i>not</i> indicate the number is composite; it only indicates the proof given is not sufficient.</p>
<p>If the certificate is malformed, the routine will carp a warning in addition to returning 0. If the &quot;verbose&quot; option is set (see &quot;prime_set_config&quot;) then if the validation fails, the reason for the failure is printed in addition to returning 0. If the &quot;verbose&quot; option is set to 2 or higher, then a message indicating success and the certificate type is also printed.</p>
<p>A later release may add support for Primo &lt;http://www.ellipsa.eu/public/primo/primo.html&gt; certificates, as all the method verifications are coded.</p> <h2>SEE ALSO</h2>
<p>Math::Prime::Util</p> <h2>AUTHORS</h2>
<p>Dana Jacobsen &lt;dana@acm.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2013 by Dana Jacobsen &lt;dana@acm.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
