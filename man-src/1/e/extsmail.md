---
title: "extsmail(1)"
name: "extsmail"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extsmail/"
description: "extsmail – robust sending of e-mail to external commands"
---

<p><code>extsmail</code> – robust sending of e-mail to external commands</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>extsmail</code></td> <td>[<var>options ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>extsmail</code> masquerades as the standard UNIX <a href="/docs/linux/man/1-sendmail/">sendmail</a>(1) when messages are sent; effectively, it notes the command line switches passed to it, and puts those, and the message contents read from stdin, into a file in a spool directory for later sending with extsmaild(1).</p> <h2>SEE ALSO</h2>
<p>extsmail.conf(5), extsmail.externals(5), extsmaild(1)</p> <h2>AUTHORS</h2>
<p><code>extsmail</code> was written by Laurence Tratt ⟨http://tratt.net/laurie/⟩</p>
