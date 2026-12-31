---

title: "ykparse(1)"
name: "ykparse"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ykparse/"
description: "ykparse – decrypt and show information inside a YubiKey OTP"
---

<p>ykparse – decrypt and show information inside a YubiKey OTP</p> <h2>SYNOPSIS</h2>
<pre><code>ykparse AESKEY TOKEN</code></pre><h2>DESCRIPTION</h2>
<p>Decrypt and display information inside a YubiKey OTP.</p> <h2>OPTIONS</h2>
<p><b>AESKEY</b></p>
<p>The 16-character AES-128 key to use in hex.</p>
<p><b>TOKEN</b></p>
<p>The modhex encoded One-Time Password (OTP).</p> <h2>EXAMPLES</h2>
<p>Typical usage of the tool is as follows.</p>
 <pre>ykparse ecde18dbe76fbd0c33330f1c354871db dteffujedcflcindvdbrblehecuitvjkjevvehjd</pre> <h2>SEE ALSO</h2>
<p>YubiKeys can be obtained from Yubico: http://www.yubico.com/</p>
