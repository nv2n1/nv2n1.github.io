---
title: "sasl_errors(3)"
name: "sasl_errors"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_errors/"
description: "sasl_errors – Cyrus SASL documentation"
---

<p>sasl_errors – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The following are the general error codes that may be returned by calls into the SASL library, and their meanings (that may vary slightly based on context).</p> <h3>Common Result Codes</h3> <dl> 
<dt><b>SASL_OK</b></dt> 
<dd>Success</dd>
</dl><dl> 
<dt><b>SASL_CONTINUE</b></dt> 
<dd>Another step is needed in authentication</dd>
</dl><dl> 
<dt><b>SASL_FAIL</b></dt> 
<dd>Generic Failure</dd>
</dl><dl> 
<dt><b>SASL_NOMEM</b></dt> 
<dd>Memory shortage failure</dd>
</dl><dl> 
<dt><b>SASL_BUFOVER</b></dt> 
<dd>Overflowed buffer</dd>
</dl><dl> 
<dt><b>SASL_NOMECH</b></dt> 
<dd>Mechanism not supported / No mechanisms matched requirements</dd>
</dl><dl> 
<dt><b>SASL_BADPROT</b></dt> 
<dd>Bad / Invalid Protocol or Protocol cancel</dd>
</dl><dl> 
<dt><b>SASL_NOTDONE</b></dt> 
<dd>Cannot request information / Not applicable until later in exchange</dd>
</dl><dl> 
<dt><b>SASL_BADPARAM</b></dt> 
<dd>Invalid Parameter Supplied</dd>
</dl><dl> 
<dt><b>SASL_TRYAGAIN</b></dt> 
<dd>Transient Failure (e.g. weak key)</dd>
</dl><dl> 
<dt><b>SASL_BADMAC</b></dt> 
<dd>Integrity Check Failed</dd>
</dl><dl> 
<dt><b>SASL_NOTINIT</b></dt> 
<dd>SASL library not initialized</dd>
</dl><h3>Client-only Result Codes</h3> <dl> 
<dt><b>SASL_INTERACT</b></dt> 
<dd>Needs user interaction</dd>
</dl><dl> 
<dt><b>SASL_BADSERV</b></dt> 
<dd>Server failed mutual authentication step</dd>
</dl><dl> 
<dt><b>SASL_WRONGMECH</b></dt> 
<dd>Mechanism does not support requested feature</dd>
</dl><h3>Server-only Result Codes</h3> <dl> 
<dt><b>SASL_BADAUTH</b></dt> 
<dd>Authentication Failure</dd>
</dl><dl> 
<dt><b>SASL_NOAUTHZ</b></dt> 
<dd>Authorization Failure</dd>
</dl><dl> 
<dt><b>SASL_TOOWEAK</b></dt> 
<dd>Mechanism too weak for this user</dd>
</dl><dl> 
<dt><b>SASL_ENCRYPT</b></dt> 
<dd>Encryption needed to use mechanism</dd>
</dl><dl> 
<dt><b>SASL_TRANS</b></dt> 
<dd>One time use of a plaintext password will enable requested mechanism for user</dd>
</dl><dl> 
<dt><b>SASL_EXPIRED</b></dt> 
<dd>Passphrase expired, must be reset</dd>
</dl><dl> 
<dt><b>SASL_DISABLED</b></dt> 
<dd>Account Disabled</dd>
</dl><dl> 
<dt><b>SASL_NOUSER</b></dt> 
<dd>User Not Found</dd>
</dl><dl> 
<dt><b>SASL_BADVERS</b></dt> 
<dd>Version mismatch with plug-in</dd>
</dl><dl> 
<dt><b>SASL_NOVERIFY</b></dt> 
<dd>User exists, but no verifier for user</dd>
</dl><h3>Password Setting Result Codes</h3> <dl> 
<dt><b>SASL_PWLOCK</b></dt> 
<dd>Passphrase locked</dd>
</dl><dl> 
<dt><b>SASL_NOCHANGE</b></dt> 
<dd>Requested change was not needed</dd>
</dl><dl> 
<dt><b>SASL_WEAKPASS</b></dt> 
<dd>Passphrase is too week for security policy.</dd>
</dl><dl> 
<dt><b>SASL_NOUSERPASS</b></dt> 
<dd>User supplied passwords are not permitted</dd>
</dl><h2>CONFORMING TO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sasl/">sasl</a>(3) &lt;#std-saslman-sasl-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
