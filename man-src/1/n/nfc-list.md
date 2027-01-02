---
title: "nfc-list(1)"
name: "nfc-list"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-list/"
description: "nfc-list – list NFC targets"
---

<p>nfc-list – list NFC targets</p> <h2>SYNOPSIS</h2>
<pre><code>nfc-list [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>nfc-list</b> is a utility for listing any available tags like ISO14443-A, FeliCa, Jewel or ISO14443-B (according to the device capabilities). It may detect several tags at once thanks to a mechanism called anti-collision but all types of tags don't support anti-collision and there is some physical limitation of the number of tags the reader can discover.</p>
<p>This tool displays all available information at selection time.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Tells <i>nfc-list</i> to be verbose and display detailed information about the targets shown. This includes SAK decoding and fingerprinting is available.</dd> 
<dt><b>-t</b> <i>X</i></dt> 
<dd>Polls only for types according to bitfield value of <i>X</i>: <p> <br/> 1: ISO14443A <br/> 2: Felica (212 kbps) <br/> 4: Felica (424 kbps) <br/> 8: ISO14443B <br/> 16: ISO14443B' <br/> 32: ISO14443B-2 ST SRx <br/> 64: ISO14443B-2 ASK CTx <br/> 128: ISO14443B iClass <br/> 256: ISO14443A-3 Jewel <br/> 512: ISO14443A-2 NFC Barcode</p> <p>So 1023 (default) polls for all types. Note that if 16, 32, 64 or 128 then 8 is selected too.</p>  </dd>
</dl> <h2>EXAMPLE</h2>
<p>For an ISO/IEC 14443-A tag (i.e.Mifare DESFire):</p>
<p> <br/> ATQA (SENS_RES): 03 44 <br/> UID (NFCID1): 04 45 35 01 db 24 80 <br/> SAK (SEL_RES): 20 <br/> ATS (ATR): 75 77 81 02 80</p>
 <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p> <h2>AUTHORS</h2>
<p>Roel Verdult &lt;roel@libnfc.org&gt;, <br/> Romain Tartière &lt;romain@libnfc.org&gt;, <br/> Romuald Conty &lt;romuald@libnfc.org&gt;.</p>
<p>This manual page was written by Romuald Conty &lt;romuald@libnfc.org&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
