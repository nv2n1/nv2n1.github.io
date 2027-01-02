---
title: "Pass::OTP::URI(3)"
name: "pass-otp-uri"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pass-otp-uri/"
description: "Pass::OTP::URI – Parse otpauth:// URI"
---

<p>Pass::OTP::URI – Parse otpauth:// URI</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pass::OTP::URI qw(parse);
    my $uri = "otpauth://totp/ACME:john.doe@email.com?secret=HXDMVJECJJWSRB3HWIZR4IFUGFTMXBOZ&amp;issuer=ACME&amp;digits=6";
    my %options = parse($uri);</code></pre><h2>FUNCTIONS</h2>
<dl> 
<dt>parse($uri)</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Pass::OTP</p>
<p>&lt;https://github.com/google/google-authenticator/wiki/Key-Uri-Format&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2024 Jan Baier</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
