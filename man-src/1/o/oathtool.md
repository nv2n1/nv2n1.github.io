---

title: "oathtool(1)"
name: "oathtool"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oathtool/"
description: "oathtool – Open AuTHentication (OATH) one-time password tool"
---

<p>oathtool – Open AuTHentication (OATH) one-time password tool</p> <h2>SYNOPSIS</h2>
<pre><code>oathtool [OPTION]... [KEY [OTP]]...</code></pre><h2>DESCRIPTION</h2>
<p>Generate and validate OATH one-time passwords. KEY and OTP is the string '-' to read from standard input, '@FILE' to read from indicated filename, or a hex encoded value (not recommended on multi-user systems).</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>--hotp</b></dt> 
<dd>use event-based HOTP mode (default=on)</dd> 
<dt><b>--totp</b>[=<i>MODE</i>]</dt> 
<dd>use time-variant TOTP mode (values &quot;SHA1&quot;, &quot;SHA256&quot;, or &quot;SHA512&quot;) (default=`SHA1')</dd> 
<dt><b>-b</b>, <b>--base32</b></dt> 
<dd>use base32 encoding of KEY instead of hex (default=off)</dd> 
<dt><b>-c</b>, <b>--counter</b>=<i>COUNTER</i></dt> 
<dd>HOTP counter value</dd> 
<dt><b>-s</b>, <b>--time-step-size</b>=<i>DURATION</i> TOTP time-step duration</dt> 
<dd>(default=`30s')</dd> 
<dt><b>-S</b>, <b>--start-time</b>=<i>TIME</i></dt> 
<dd>when to start counting time steps for TOTP (default=`1970-01-01 00:00:00 UTC')</dd> 
<dt><b>-N</b>, <b>--now</b>=<i>TIME</i></dt> 
<dd>use this time as current time for TOTP (default=`now')</dd> 
<dt><b>-d</b>, <b>--digits</b>=<i>DIGITS</i></dt> 
<dd>number of digits in one-time password</dd> 
<dt><b>-w</b>, <b>--window</b>=<i>WIDTH</i></dt> 
<dd>number of additional OTPs to generate or validate against</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>explain what is being done (default=off)</dd>
</dl> <h2>EXAMPLES</h2>
<p>To generate a time-based (TOTP) one-time password from a key protected by GnuPG:</p>
<p> <br/> $ gpg --decrypt --quiet ~/.my-totp-secret.asc | oathtool --totp -</p>
<p>How to create the encrypted file is outside of scope of this manual, see <a href="/docs/linux/man/1-gpg/">gpg</a>(1), however the following two commands may help you to encrypt the secret symmetrically (using a password) or asymmetrically (if you have created a private key), respectively. You will need to provide the secret from the terminal after invoking the commands.</p>
<p> <br/> $ gpg --symmetric &gt; ~/.my-totp-secret.asc <br/> $ gpg --encrypt --default-recipient-self &gt; ~/.my-totp-secret.asc</p>
<p>For easier reading, the rest of this man page provides the KEY and OTP on the command line. Keep in mind that this usage is not recommended since on most multi-user systems, command-line parameters of running processes can be seen by other users.</p>
<p>To generate the first event-based (HOTP) one-time password for an all-zero key:</p>
<p> <br/> $ echo 00 | oathtool - <br/> 328482 <br/> $</p>
<p>Sometime you want to generate more than a single OTP. To generate 10 additional event-based one-time passwords, with the secret key used in the examples of RFC 4226, use the -w (--window) parameter:</p>
<p> <br/> $ oathtool -w 10 3132333435363738393031323334353637383930 <br/> 755224 <br/> 287082 <br/> 359152 <br/> 969429 <br/> 338314 <br/> 254676 <br/> 287922 <br/> 162583 <br/> 399871 <br/> 520489 <br/> 403154 <br/> $</p>
<p>In the last output, the counter for the first OTP was 0, the second OTP had a counter of 1, and so on up to 10.</p>
<p>In order to use keys encoded in Base32 instead of hex, you may provide the -b (--base32) parameter:</p>
<p> <br/> $ oathtool --base32 -w 3 GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ <br/> 755224 <br/> 287082 <br/> 359152 <br/> 969429 <br/> $</p>
<p>The tool ignore whitespace in base32 data and re-add padding if necessary, thus you may supply keys formatted like the one below.</p>
<p> <br/> $ oathtool --base32 --totp &quot;gr6d 5br7 25s6 vnck v4vl hlao re&quot; <br/> 977872 <br/> $</p>
<p>To generate a particular OTP, use the -c (--counter) parameter to give the exact position directly:</p>
<p> <br/> $ oathtool -c 5 3132333435363738393031323334353637383930 <br/> 254676 <br/> $</p>
<p>To validate a HOTP one-time password supply the OTP last on the command line:</p>
<p> <br/> $ oathtool -w 10 3132333435363738393031323334353637383930 969429 <br/> 3 <br/> $</p>
<p>The output indicates the counter that was used. It works by starting with counter 0 and increment until it founds a match (or not), within the supplied window of 10 OTPs.</p>
<p>The tool supports time-variant one-time passwords, in so called TOTP mode. Usage is similar, but --totp needs to be provided:</p>
<p> <br/> $ oathtool --totp 00 <br/> 943388 <br/> $</p>
<p>Don't be alarmed if you do not get the same output, this is because the output depends on the current time. To generate a TOTP for a particular fixed time use the -N (--now) parameter:</p>
<p> <br/> $ oathtool --totp --now &quot;2008-04-23 17:42:17 UTC&quot; 00 <br/> 974945 <br/> $</p>
<p>The format is a mostly free format human readable date string such as &quot;Sun, 29 Feb 2004 16:21:42 -0800&quot; or &quot;2004-02-29 16:21:42&quot; or even &quot;next Thursday&quot;. It is the same used as the --date parameter of the <a href="/docs/linux/man/1-date/">date</a>(1) tool.</p>
<p>The default MAC algorithm to use with TOTP is HMAC-SHA1 and this is what is usually used. The tool supports two other MACs, namely the HMAC-SHA256 and HMAC-SHA512 as well. To use either of these, qualify the --totp parameter with a value. Use &quot;SHA256&quot; for HMAC-SHA256 and &quot;SHA512&quot; for HMAC-SHA512. The following demonstrate generating one of the RFC 6238 test vectors.</p>
<p> <br/> $ oathtool --totp=SHA256 --digits=8 --now &quot;2009-02-13 23:31:30 UTC&quot; 3132333435363738393031323334353637383930313233343536373839303132 <br/> 91819424 <br/> $</p>
<p>You may generate several TOTPs by specifying the --window parameter, similar to how it works for HOTP. The OTPs generated here will be for the initial time (normally current time) and then each following time step (e.g., 30 second window).</p>
<p> <br/> $ oathtool --totp 00 -w5 <br/> 815120 <br/> 003818 <br/> 814756 <br/> 184042 <br/> 582326 <br/> 733842 <br/> $</p>
<p>You can validate a TOTP one-time password by supplying the secret and a window parameter (number of time steps before or after current time):</p>
<p> <br/> $ oathtool --totp -w 5 00 `oathtool --totp 00` <br/> 0 <br/> $</p>
<p>Similar when generating TOTPs, you can use a -N (--now) parameter to specify the time to use instead of the current time:</p>
<p> <br/> $ oathtool --totp --now=&quot;2005-03-18 01:58:29 UTC&quot; -w 10000000 3132333435363738393031323334353637383930 89005924 <br/> 4115227 <br/> $</p>
<p>The previous test uses values from the TOTP specification and will stress test the tool because the expected window is around 4 million time-steps.</p>
<p>There are two system parameters for TOTP: the time-step size and the time start.</p>
<p>By default the time-step size is 30 seconds, which means you get a new OTP every 30 seconds. You may modify this with the -s (--time-step-size) parameter:</p>
<p> <br/> $ oathtool --totp --time-step-size=45s 00 <br/> 109841 <br/> $</p>
<p>The values are valid ISO-8601 durations, see: http://en.wikipedia.org/wiki/ISO_8601#Durations</p>
<p>The time start is normally 1970-01-01 00:00:00 UTC but you may change it using the -S (--start-time):</p>
<p> <br/> $ oathtool --totp --start-time &quot;1980-01-01 00:00:00 UTC&quot; 00 <br/> 273884 <br/> $</p>
<p>To get more information about what the tool is using use the -v (--verbose) parameter. Finally, to generate the last TOTP (for SHA-1) in the test vector table of RFC 6238 you can invoke the tool like this:</p>
<p> <br/> $ oathtool --totp -v -N &quot;2033-05-18 03:33:20 UTC&quot; -d8 3132333435363738393031323334353637383930 <br/> Hex secret: 3132333435363738393031323334353637383930 <br/> Base32 secret: GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ <br/> Digits: 8 <br/> Window size: 0 <br/> TOTP mode: SHA1 <br/> Step size (seconds): 30 <br/> Start time: 1970-01-01 00:00:00 UTC (0) <br/> Time now: 2033-05-18 03:33:20 UTC (2000000000) <br/> Counter: 0x3F940AA (66666666)</p>
<p> <br/> 69279037 <br/> $</p> <h2>AUTHOR</h2>
<p>Written by Simon Josefsson.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: oath-toolkit-help@nongnu.org <br/> OATH Toolkit home page: &lt;https://oath-toolkit.codeberg.page/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
