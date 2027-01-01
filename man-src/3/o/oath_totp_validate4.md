---
title: "oath_totp_validate4(3)"
name: "oath_totp_validate4"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oath_totp_validate4/"
description: "oath_totp_validate4 – API function"
---

<p>oath_totp_validate4 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oath.h&gt;
int oath_totp_validate4(const char * secret, size_t secret_length, time_t now, unsigned time_step_size, time_t start_offset, size_t window, int * otp_pos, uint64_t * otp_counter, int flags, const char * otp);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * secret</dt> 
<dd>the shared secret string</dd> 
<dt>size_t secret_length</dt> 
<dd>length of <i>secret</i></dd> 
<dt>time_t now</dt> 
<dd>Unix time value to validate TOTP for</dd> 
<dt>unsigned time_step_size</dt> 
<dd>time step system parameter (typically 30)</dd> 
<dt>time_t start_offset</dt> 
<dd>Unix time of when to start counting time steps (typically 0)</dd> 
<dt>size_t window</dt> 
<dd>how many OTPs after/before start OTP to test</dd> 
<dt>int * otp_pos</dt> 
<dd>output search position in search window (may be NULL).</dd> 
<dt>uint64_t * otp_counter</dt> 
<dd>counter value used to calculate OTP value (may be NULL).</dd> 
<dt>int flags</dt> 
<dd>flags indicating mode, one of <b>oath_totp_flags</b></dd> 
<dt>const char * otp</dt> 
<dd>the OTP to validate.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Validate an OTP according to OATH TOTP algorithm per RFC 6238.</p>
<p>Currently only OTP lengths of 6, 7 or 8 digits are supported. This restrictions may be lifted in future versions, although some limitations are inherent in the protocol.</p>
<p>The <i>flags</i> parameter may be used to change the MAC function, for example <b>OATH_TOTP_HMAC_SHA256</b> or <b>OATH_TOTP_HMAC_SHA512</b>.</p> <h2>RETURNS</h2>
<p>Returns absolute value of position in OTP window (zero is first position), or <b>OATH_INVALID_OTP</b> if no OTP was found in OTP window, or an error code.</p> <h2>SINCE</h2>
<p>2.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. liboath home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
