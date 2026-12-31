---
title: "oath_hotp_generate(3)"
name: "oath_hotp_generate"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oath_hotp_generate/"
description: "oath_hotp_generate – API function"
---

<p>oath_hotp_generate – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oath.h&gt;
int oath_hotp_generate(const char * secret, size_t secret_length, uint64_t moving_factor, unsigned digits, bool add_checksum, size_t truncation_offset, char * output_otp);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * secret</dt> 
<dd>the shared secret string</dd> 
<dt>size_t secret_length</dt> 
<dd>length of <i>secret</i></dd> 
<dt>uint64_t moving_factor</dt> 
<dd>a counter indicating the current OTP to generate</dd> 
<dt>unsigned digits</dt> 
<dd>number of requested digits in the OTP, excluding checksum</dd> 
<dt>bool add_checksum</dt> 
<dd>whether to add a checksum digit or not</dd> 
<dt>size_t truncation_offset</dt> 
<dd>use a specific truncation offset</dd> 
<dt>char * output_otp</dt> 
<dd>output buffer, must have room for the output OTP plus zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Generate a one-time-password using the HOTP algorithm as described in RFC 4226.</p>
<p>Use a value of <b>OATH_HOTP_DYNAMIC_TRUNCATION</b> for <i>truncation_offset</i> unless you really need a specific truncation offset.</p>
<p>To find out the size of the OTP you may use the <b>OATH_HOTP_LENGTH()</b> macro. The <i>output_otp</i> buffer must be have room for that length plus one for the terminating NUL.</p>
<p>Currently only values 6, 7 and 8 for <i>digits</i> are supported, and the <i>add_checksum</i> value is ignored. These restrictions may be lifted in future versions, although some limitations are inherent in the protocol.</p> <h2>RETURNS</h2>
<p>On success, <b>OATH_OK</b> (zero) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. liboath home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
