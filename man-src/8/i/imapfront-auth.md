---
title: "imapfront-auth(8)"
name: "imapfront-auth"
section: "8"
letter: "i"
url: "/docs/linux/man/8-imapfront-auth/"
description: "imapfront-auth – IMAP Front End"
---

<p>imapfront-auth – IMAP Front End</p> <h2>SYNOPSIS</h2>
<pre><code>imapfront-auth program [ args ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>imapfront-auth</b> provides IMAP authentication using CVM modules. The <i>LOGIN</i> command is authenticated via the CVM named by <i>$CVM_SASL_PLAIN</i>. If authentication succeeds, it sets up the environment and executes <i>program</i>. It also offers RFC 1734 compliant AUTH support through ``cvm-sasl''. The environment is set up for use with Courier IMAP.</p> <h2>SEE ALSO</h2>
<p>smtpfront(8), pop2fron(8)</p>
<p> <br/> http://untroubled.org/mailfront/ <br/> http://untroubled.org/cvm/ <br/> http://untroubled.org/mailfront/cvm-sasl.html</p>
