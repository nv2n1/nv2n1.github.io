---
title: "oath_totp_generate2(3)"
name: "oath_totp_generate2"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oath_totp_generate2/"
description: "oath_totp_generate2 – API function"
---

<p>oath_totp_generate2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oath.h&gt;
int oath_totp_generate2(const char * secret, size_t secret_length, time_t now, unsigned time_step_size, time_t start_offset, unsigned digits, int flags, char * output_otp);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * secret</dt> 
<dd>the shared secret string</dd> 
<dt>size_t secret_length</dt> 
<dd>length of <i>secret</i></dd> 
<dt>time_t now</dt> 
<dd>Unix time value to compute TOTP for</dd> 
<dt>unsigned time_step_size</dt> 
<dd>time step system parameter (typically 30)</dd> 
<dt>time_t start_offset</dt> 
<dd>Unix time of when to start counting time steps (typically 0)</dd> 
<dt>unsigned digits</dt> 
<dd>number of requested digits in the OTP, excluding checksum</dd> 
<dt>int flags</dt> 
<dd>flags indicating mode, one of <b>oath_totp_flags</b></dd> 
<dt>char * output_otp</dt> 
<dd>output buffer, must have room for the output OTP plus zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Generate a one-time-password using the time-variant TOTP algorithm described in RFC 6238. The input parameters are taken as time values.</p>
<p>The system parameter <i>time_step_size</i> describes how long the time window for each OTP is. The recommended value is 30 seconds, and you can use the value 0 or the symbol <b>OATH_TOTP_DEFAULT_TIME_STEP_SIZE</b> to indicate this.</p>
<p>The system parameter <i>start_offset</i> denote the Unix time when time steps are started to be counted. The recommended value is 0, to fall back on the Unix epoch) and you can use the symbol <b>OATH_TOTP_DEFAULT_START_TIME</b> to indicate this.</p>
<p>The <i>output_otp</i> buffer must have room for at least <i>digits</i> characters, plus one for the terminating NUL.</p>
<p>Currently only values 6, 7 and 8 for <i>digits</i> are supported. This restriction may be lifted in future versions.</p>
<p>The <i>flags</i> parameter may be used to change the MAC function, for example <b>OATH_TOTP_HMAC_SHA256</b> or <b>OATH_TOTP_HMAC_SHA512</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>OATH_OK</b> (zero) is returned, otherwise an error code is returned.</p> <h2>SINCE</h2>
<p>2.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. liboath home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
