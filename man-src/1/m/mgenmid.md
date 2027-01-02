---
title: "mgenmid(1)"
name: "mgenmid"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mgenmid/"
description: "mgenmid – generate a Message-ID"
---

<p><code>mgenmid</code> – generate a Message-ID</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mgenmid</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mgenmid</code> generates and prints a unique Message-ID. The Message-ID consists of an encrypted timestamp, a random value, and a fully qualified domain name.</p>
<p>The fully qualified domain name is arrived at by:</p>
<ol> <li>Using ‘<code>FQDN:</code>’ from ${MBLAZE:-$HOME/.mblaze}/profile (if set).</li> <li>Resolving the current hostname.</li> <li>Using the domain component of the mail address in ‘<code>Local-Mailbox:</code>’ from ${MBLAZE:-$HOME/.mblaze}/profile (if set).</li>
</ol>
<p>If these steps don't result in a fully qualified domain name, <code>mgenmid</code> fails.</p> <h2>EXIT STATUS</h2>
<p>The <code>mgenmid</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mblaze-profile(5)</p>
<p><cite>M. Curtin and J. Zawinski, Recommendations for generating Message IDs, draft-ietf-usefor-message-id-01.txt, July 1998.</cite></p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mgenmid</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
