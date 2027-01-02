---
title: "irobex_palm3(1)"
name: "irobex_palm3"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irobex_palm3/"
description: "irobex_palm3 – Send to or receive files from a Palm handheld device"
---

<p>irobex_palm3 – Send to or receive files from a Palm handheld device</p> <h2>SYNOPSIS</h2>
<pre><code>irobex_palm3 [-h creator_id] [file...]</code></pre><h2>DESCRIPTION</h2>
<p>irobex_palm3 is a small utility to transfer files from or to a Palm handheld device by using an infrared (IrDA) port. If no parameter is specified, the program goes into receive mode.</p>
<p>This program is designed to be an example application for the openobex library.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Choose a creator ID, e.g. &quot;memo&quot;, &quot;addr&quot;, &quot;todo&quot;, &quot;date&quot; or &quot;Inch&quot;. The id must be exactly 4 characters long and serves as hint for the remote device and thus may be case-sensitive. The default is &quot;memo&quot;.</p> <h2>SEE ALSO</h2>
<p>ircp(1), irxfer(1)</p> <h2>AUTHOR</h2>
<p><b>Hendrik Sattler</b> &lt;post@hendrik-sattler.de&gt;</p>
<p>initial version of manpage</p>
