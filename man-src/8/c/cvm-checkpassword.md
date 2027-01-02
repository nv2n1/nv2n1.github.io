---
title: "cvm-checkpassword(8)"
name: "cvm-checkpassword"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cvm-checkpassword/"
description: "cvm-checkpassword – checkpassword interface for CVM modules"
---

<p>cvm-checkpassword – checkpassword interface for CVM modules</p> <h2>SYNOPSIS</h2>
<pre><code>cvm-checkpassword CVM Command [ arguments ... ]</code></pre><h2>DESCRIPTION</h2><p> http://cr.yp.to/checkpwd/interface.html <br/> http://untroubled.org/cvm/cvm.html</p>
<p>See the above links for details on both the CVM and checkpassword interfaces. To use this interface with <b>qmail-pop3d</b>(8), use the following command line:</p>
<p> <br/> /var/qmail/bin/qmail-popup \ <br/> cvm-checkpassword cvm-unix \ <br/> /var/qmail/bin/qmail-pop3d ./Maildir/</p>
<p><b>Note:</b> The default mode of operations for this module is to attempt to split a domain name from the account name. If this is not desirable, set $CVM_ACCOUNT_SPLIT_CHARS to an empty string.</p> <h2>SEE ALSO</h2>
<p>cvm-pwfile(8), cvm-qmail(8), cvm-unix(8), cvm-sql(8), cvm-vmailmgr(8), cvm-benchclient(8), cvm-testclient(8)</p>
<p> <br/> http://untroubled.org/cvm/cvm.html</p>
