---

title: "ykgenerate(1)"
name: "ykgenerate"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ykgenerate/"
description: "ykgenerate – construct and encrypt an OTP from given data"
---

<p>ykgenerate – construct and encrypt an OTP from given data</p> <h2>SYNOPSIS</h2>
<pre><code>ykgenerate AESKEY YK_INTERNALNAME YK_COUNTER YK_LOW YK_HIGH YK_USE</code></pre><h2>DESCRIPTION</h2>
<p>Generate OTPs by encrypting given values under the given encryption key.</p> <h2>OPTIONS</h2>
<p><b>AESKEY</b></p>
<p>The 16-character AES-128 key to use in hex.</p>
<p><b>YK_INTERNALNAME</b></p>
<p>Hex encoded internal identity (48 bit).</p>
<p><b>YK_COUNTER</b></p>
<p>Hex encoded counter (16 bit).</p>
<p><b>YK_LOW</b></p>
<p>Hex encoded timestamp low (16 bit).</p>
<p><b>YK_HIGH</b></p>
<p>Hex encoded timestamp high (8bit).</p>
<p><b>YK_USE</b></p>
<p>Hex encoded use (8 bit).</p> <h2>EXAMPLES</h2>
<p>Typical usage of the tool is as follows.</p>
 <pre>ykgenerate ecde18dbe76fbd0c33330f1c354871db 8792ebfe26cc 0013 c0a8 00 10</pre> <p>Use <a href="/docs/linux/man/1-ykparse/">ykparse</a>(1) to decode the resulting OTP.</p> <h2>SEE ALSO</h2>
<p>YubiKeys can be obtained from Yubico: http://www.yubico.com/</p>
