---
title: "securetty(5)"
name: "securetty"
section: "5"
letter: "s"
url: "/docs/linux/man/5-securetty/"
description: "securetty – list of terminals on which root is allowed to login"
---

<p>securetty – list of terminals on which root is allowed to login</p> <h2>DESCRIPTION</h2>
<p>The file <i>/etc/securetty</i> contains the names of terminals (one per line, without leading <i>/dev/</i>) which are considered secure for the transmission of certain authentication tokens.</p>
<p>It is used by (some versions of) <b><a href="/docs/linux/man/1-login/">login</a></b>(1) to restrict the terminals on which root is allowed to login. See <b>login.defs</b>(5) if you use the shadow suite.</p>
<p>On PAM enabled systems, it is used for the same purpose by <b><a href="/docs/linux/man/8-pam_securetty/">pam_securetty</a></b>(8) to restrict the terminals on which empty passwords are accepted.</p> <h2>FILES</h2>
<p><i>/etc/securetty</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b>login.defs</b>(5), <b><a href="/docs/linux/man/8-pam_securetty/">pam_securetty</a></b>(8)</p>
