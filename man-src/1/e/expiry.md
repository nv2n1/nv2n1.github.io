---

title: "expiry(1)"
name: "expiry"
section: "1"
letter: "e"
url: "/docs/linux/man/1-expiry/"
description: "expiry – check and enforce password expiration policy"
---

<p>expiry – check and enforce password expiration policy</p> <h2>SYNOPSIS</h2>
<pre><code>expiry option</code></pre><h2>DESCRIPTION</h2>
<p>The <b>expiry</b> command checks (<b>-c</b>) the current password expiration and forces (<b>-f</b>) changes when required. It is callable as a normal user command.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>expiry</b> command are:</p>
<p><b>-c</b>, <b>--check</b></p>
<p>Check the password expiration of the current user.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Force a password change if the current user has an expired password.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p> <h2>FILES</h2>
<p>/etc/passwd</p>
<p>User account information.</p>
<p>/etc/shadow</p>
<p>Secure user account information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5).</p>
