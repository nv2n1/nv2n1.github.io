---
title: "vpbscan(1)"
name: "vpbscan"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vpbscan/"
description: "vpbscan – Scan the PCI bus for Voicetronix hardware"
---

<p>vpbscan – Scan the PCI bus for Voicetronix hardware</p> <h2>SYNOPSIS</h2>
<pre><code>vpbscan</code></pre><h2>DESCRIPTION</h2>
<p>The <b>vpbscan</b> command will detect any installed Voicetronix hardware and report its configuration to <i>stdout</i>.</p>
<p>Unlike <b>vpbconf</b> it can do this even if none of the hardware drivers are loaded yet. It is used by <b>VpbConfigurator</b> to determine the initial config to use.</p> <h2>SEE ALSO</h2>
<p><b>vpbconf</b>(1) <b>VpbConfigurator</b>(1)</p> <h2>AUTHOR</h2>
<p>Voicetronix &lt;support@voicetronix.com.au&gt;</p>
<p>This manual page was written by Ron &lt;ron@debian.org&gt;, for the Debian project (but may be used by others).</p>
