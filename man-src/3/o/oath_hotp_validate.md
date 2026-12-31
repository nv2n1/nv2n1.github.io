---
title: "oath_hotp_validate(3)"
name: "oath_hotp_validate"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oath_hotp_validate/"
description: "oath_hotp_validate – API function"
---

<p>oath_hotp_validate – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oath.h&gt;
int oath_hotp_validate(const char * secret, size_t secret_length, uint64_t start_moving_factor, size_t window, const char * otp);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * secret</dt> 
<dd>the shared secret string</dd> 
<dt>size_t secret_length</dt> 
<dd>length of <i>secret</i></dd> 
<dt>uint64_t start_moving_factor</dt> 
<dd>start counter in OTP stream</dd> 
<dt>size_t window</dt> 
<dd>how many OTPs after start counter to test</dd> 
<dt>const char * otp</dt> 
<dd>the OTP to validate.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Validate an OTP according to OATH HOTP algorithm per RFC 4226.</p>
<p>Currently only OTP lengths of 6, 7 or 8 digits are supported. This restrictions may be lifted in future versions, although some limitations are inherent in the protocol.</p> <h2>RETURNS</h2>
<p>Returns position in OTP window (zero is first position), or <b>OATH_INVALID_OTP</b> if no OTP was found in OTP window, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. liboath home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
