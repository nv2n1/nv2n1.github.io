---
title: "nfc-poll(1)"
name: "nfc-poll"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-poll/"
description: "nfc-poll – poll first available NFC target"
---

<p>nfc-poll – poll first available NFC target</p> <h2>SYNOPSIS</h2>
<pre><code>nfc-poll</code></pre><h2>DESCRIPTION</h2>
<p><b>nfc-poll</b> is a utility for polling any available target (tags but also NFCIP targets) using ISO14443-A, FeliCa, Jewel and ISO14443-B modulations.</p>
<p>This tool uses hardware polling feature if available (ie. PN532) or switch back to software polling, it will display available information retrieved from the tag.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Tells <i>nfc-poll</i> to be verbose and display detailed information about the targets shown. This includes SAK decoding and fingerprinting is available.  </dd>
</dl> <h2>IMPORTANT</h2>
<p>There are some well-know limits with this example: <br/> - Even with NDO_AUTO_14443_4A enabled (default), <b>nfc-poll</b> can miss ATS. That due to the way the PN532 use to poll for ISO14443 type A, it will attempt to find ISO14443-4-only targets, then ISO14443-3. If your ISO14443-4 target is present when PN532 looks for ISO14443-4-only, ATS will be retrieved. But if your target enter the field during ISO14443-3, RATS will not be sent and ATS not retrieved. <br/> - <b>nfc-poll</b> can show up only one card while two are in field. That's due, again, to the way the PN532 poll for targets. It will stop polling when one modulation got a result, so if you have, for example, one ISO14443-3 (eg. Mifare Ultralight) and one ISO14443-4 (eg. Mifare DESFire), it will probably return only the ISO14443-4.</p> <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p> <h2>AUTHORS</h2>
<p>Romuald Conty &lt;romuald@libnfc.org&gt;</p>
<p>This manual page was written by Romuald Conty &lt;romuald@libnfc.org&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
