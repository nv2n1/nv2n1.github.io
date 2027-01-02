---
title: "pam_barada(8)"
name: "pam_barada"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_barada/"
description: "pam_barada – PAM module to allow HOTP authentication"
---

<p>pam_barada – PAM module to allow HOTP authentication</p> <h2>SYNOPSIS</h2>
<pre><code>pam_barada.so</code></pre><h2>DESCRIPTION</h2>
<p>This PAM module is designed to provide two-factor authentication support, based on an algorithm outlined in RFC 4226 known as HOTP.</p>
<p>And that's why this exists. It's an implementation of the HOTP protocol in the form of a PAM module. Basically, in addition to a normal password, users are also assigned a 128 bit key and arbitrary-length PIN number. Every time you'd like to login using a OTP, you calculate a secure hash based on your assigned PIN and an increasing counter, the result of which is a six character one time password.</p>
<p>While this module could be used in conjunction with many different client devices, it was written specifically with Android devices in mind. There is companion software which runs on Android, so that your phone essentially becomes a SecureID token. All you need to do is open up the software, type in your PIN, and you get back a 6-character number that you can use to login to your system.</p> <h2>MODULE TYPES PROVIDED</h2>
<p>Only the <b>auth</b> type is provided.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Add the following line to /etc/pam.d/login to HOTP style login:</dt> 
<dd> <p>auth sufficient pam_barada.so</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>barada-add</b>(8), <b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5)</p>

<dl> 
<dt>RFC 4226 - HOTP: An HMAC-Based One-Time Password Algorithm</dt> 
<dd>http://www.rfc-editor.org/rfc/rfc4226.txt  </dd>
</dl>
