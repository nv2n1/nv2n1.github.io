---
title: "vpbconf(1)"
name: "vpbconf"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vpbconf/"
description: "vpbconf – Describe installed Voicetronix hardware"
---

<p>vpbconf – Describe installed Voicetronix hardware</p> <h2>SYNOPSIS</h2>
<pre><code>vpbconf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>vpbconf</b> command provides information about Voicetronix hardware obtained from the relevant drivers and reports it to <i>stdout</i>.</p>
<p>It is used at runtime by <b>openpbx</b> if its output is not already recorded in <i>/etc/openpbx/cards.conf</i>. The relevant drivers for the hardware must already be installed for <b>vpbconf</b> to query.</p> <h2>SEE ALSO</h2>
<p><b>vpbscan</b>(1) <b>openpbx</b>(1)</p> <h2>AUTHOR</h2>
<p>Voicetronix &lt;support@voicetronix.com.au&gt;</p>
<p>This manual page was written by Ron &lt;ron@debian.org&gt;, for the Debian project (but may be used by others).</p>
