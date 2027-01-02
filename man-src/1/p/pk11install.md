---
title: "pk11install(1)"
name: "pk11install"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pk11install/"
description: "coolkey-pk11install – Add Coolkey to Mozilla NSS"
---

<p><code>coolkey-pk11install</code> – Add Coolkey to Mozilla NSS</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>coolkey-pk11install</code></td> <td>[<code>-i</code>] [<code>-u</code>] [<code>-v</code>] [<code>-p</code>] <var>PATH</var> <p>Options are (i, install) (u, uninstall) (v, verbose) (p, path)</p> </td> </tr>
</table><h2>INTRODUCTION</h2>
<p><code>coolkey-pk11install</code> Handles placing the coolkey loadable modules in the right place for integration with web browsers and mail user agents that use Mozilla NSS.</p>
<p>&quot;pk11install is really a generic tool that probably should be moved to NSS (you can change the parameters and install any PKCS #11 module).&quot; ... &quot;It differs form modutil in that it doesn't try to load the module itself to install it. It also differs from modutil in that it 'knows' where several NSS apps store their database (OK, where old netscape and modern mozilla apps). You can run it as a user and install your favorite PKCS #11 module into all the browsers/mailreaders you have installed.&quot; <br/> - Bob Relyea, a coolkey developer.</p> <h2>SUMMARY</h2>
<p>(Good luck)</p> <h2>FILES</h2>
<p>None. It is up to the user to keep track of state when necessary.</p> <h2>SEE ALSO</h2>
<p>mozilla(1),</p> <h2>HISTORY</h2>
<p>An LGPL licensed security module to allow Smart Card use.</p> <h2>BUGS</h2>
<p>Maybe too many.</p>
