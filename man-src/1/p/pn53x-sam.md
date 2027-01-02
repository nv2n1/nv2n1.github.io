---
title: "pn53x-sam(1)"
name: "pn53x-sam"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pn53x-sam/"
description: "pn53x-sam – PN53x SAM communication demonstration tool"
---

<p>pn53x-sam – PN53x SAM communication demonstration tool</p> <h2>SYNOPSIS</h2>
<pre><code>pn53x-sam</code></pre><h2>DESCRIPTION</h2>
<p><b>pn53x-sam</b> is a utility attempt to test a simple connection with a SAM (Secure Access Module) in several modes.</p>
<p>To run this utility you must have a SAM (like the NXP's P5CN072 chip) successfully connected to your PN53x chip.</p>
<p>Warning: the SAM inside a Touchatag/ACR122U is <i>not</i> hooked to the PN532 but to the intermediate controller so <b>pn53x-sam</b> won't work with a Touchatag/ACR122U.</p>
 <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p> <h2>AUTHORS</h2>
<p>Emanuele Bertoldi &lt;emanuele.bertoldi@gmail.com&gt;</p>
<p>This manual page was written by Emanuele Bertoldi &lt;emanuele.bertoldi@gmail.com&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
