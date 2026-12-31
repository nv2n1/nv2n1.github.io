---

title: "ykchalresp(1)"
name: "ykchalresp"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ykchalresp/"
description: "ykchalresp – Perform challenge-response operation with YubiKey"
---

<p>ykchalresp – Perform challenge-response operation with YubiKey</p> <h2>SYNOPSIS</h2>
<pre><code>ykchalresp [-nkey] [-1 | -2] [-H | -Y] [-N] [-x] [-v] [-6 | -8] [-t] [-iFILE] [-V] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>Send a challenge to a YubiKey, and read the response. The YubiKey can be configured with two different C/R modes — the standard one is a 160 bits HMAC-SHA1, and the other is a YubiKey OTP mimicking mode, meaning two subsequent calls with the same challenge will result in different responses.</p> <h2>OPTIONS</h2>
<p><b>-nkey</b></p>
<p>send the challenge to the nth key found.</p>
<p><b>-1</b></p>
<p>send the challenge to slot 1. This is the default</p>
<p><b>-2</b></p>
<p>send the challenge to slot 2.</p>
<p><b>-H</b></p>
<p>send a 64 byte HMAC challenge. This is the default.</p>
<p><b>-Y</b></p>
<p>send a 6 byte Yubico OTP challenge.</p>
<p><b>-N</b></p>
<p>non-blocking mode — abort if the YubiKey is configured to require a key press before sending the response.</p>
<p><b>-x</b></p>
<p>challenge is hex encoded.</p>
<p><b>-v</b></p>
<p>enable verbose mode.</p>
<p><b>-6</b></p>
<p>output the response in OATH format, 6 digits.</p>
<p><b>-8</b></p>
<p>output the response in OATH format, 8 digits.</p>
<p><b>-t</b></p>
<p>use current time as challenge instead of reading challenge from command line (as in default TOTP mode, seconds since 1970-01-01 00:00:00 / 30 encoded as an 8 byte challenge).</p>
<p><b>-i</b><i>FILE</i></p>
<p>take challenge from FILE instead of as an argument. If file is - challenge is read from STDIN</p>
<p><b>-V</b></p>
<p>print tool version and exit.</p> <h2>EXAMPLE</h2>
<p>The YubiKey challenge-response operation can be demonstrated using the <b>NIST PUB 198 A.2</b> test vector.</p>
<p>First, program a YubiKey with the test vector :</p>
 <pre>$ ykpersonalize -2 -ochal-resp -ochal-hmac -ohmac-lt64 -a303132333435363738393a3b3c3d3e3f40414243
 ...
Commit? (y/n) [n]: y
$</pre> <p>Now, send the NIST test challenge to the YubiKey and verify the result matches the expected :</p>
 <pre>$ ykchalresp -2 'Sample #2'
0922d3405faa3d194f82a45830737d5cc6c75d24
$</pre> <h2>BUGS</h2>
<p>Report ykchalresp bugs in the issue tracker https://github.com/Yubico/yubikey-personalization/issues</p> <h2>SEE ALSO</h2>
<p>The ykpersonalize home page https://developers.yubico.com/yubikey-personalization/</p>
<p>YubiKeys can be obtained from Yubico http://www.yubico.com/</p>
