---
title: "Pass::OTP(3)"
name: "pass-otp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pass-otp/"
description: "Pass::OTP – Perl implementation of HOTP / TOTP algorithms"
---

<p>Pass::OTP – Perl implementation of HOTP / TOTP algorithms</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pass::OTP qw(otp);
    use Pass::OTP::URI qw(parse);
    my $uri = "otpauth://totp/ACME:john.doe@email.com?secret=HXDMVJECJJWSRB3HWIZR4IFUGFTMXBOZ&amp;issuer=ACME&amp;digits=6";
    my $otp_code = otp(parse($uri));</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Pass::OTP&quot; module provides implementation of HOTP and TOTP algorithms according to the RFC 4226 and RFC 6238.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>hotp(%options)</dt> 
<dd>Computes HMAC-based One-time Password (RFC 4226).  <pre>    HOTP(K,C) = Truncate(HMAC-SHA-1(K,C))
    </pre> <p>Step 1: Generate an HMAC-SHA-1 value</p>  <pre>    Let HS = HMAC-SHA-1(K,C)
    </pre> <p>Step 2: Generate a 4-byte string (Dynamic Truncation)</p>  <pre>    Let Sbits = DT(HS)
    </pre> <p>Step 3: Compute an HOTP value</p>  <pre>    Let Snum = StToNum(Sbits)       # Convert S to a number in 0..2^{31}-1
    Return D = Snum mod 10^Digit    # D us a number in the range 0..10^{Digit}-1
    </pre> </dd> 
<dt>totp(%options)</dt> 
<dd>Computes Time-based One-time Password (RFC 6238).  <pre>    TOTP = HOTP(K,T)
    T = (Current Unix time - T0) / X
    </pre> </dd> 
<dt>otp(%options)</dt> 
<dd>Convenience wrapper which calls totp/hotp according to options.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Digest::HMAC</p>
<p><b><a href="/docs/linux/man/1-oathtool/">oathtool</a></b>(1)</p>
<p>RFC 4226 RFC 6238</p>
<p>&lt;https://github.com/google/google-authenticator/wiki/Key-Uri-Format&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2020 Jan Baier</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
