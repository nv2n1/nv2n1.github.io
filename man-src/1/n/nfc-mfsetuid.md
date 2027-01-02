---
title: "nfc-mfsetuid(1)"
name: "nfc-mfsetuid"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-mfsetuid/"
description: "nfc-mfsetuid – MIFARE 1K special card UID setting and recovery tool"
---

<p>nfc-mfsetuid – MIFARE 1K special card UID setting and recovery tool</p> <h2>SYNOPSIS</h2>
<pre><code>nfc-mfsetuid [ UID ]</code></pre><h2>DESCRIPTION</h2>
<p><b>nfc-mfsetuid</b> is a MIFARE tool that allows setting of UID on special versions (Chinese clones) of Mifare 1K cards. It will also recover damaged cards that have had invalid data written to block 0 (e.g. wrong BCC). Currently only 4 Byte UID is supported. Specify an eight hex character UID or leave blank for the default '01234567'.</p>
 <h2>OPTIONS</h2>
<p><b>-f</b> Format. Wipe all data (set to 0xFF) and reset ACLs to defaults.</p>
<p><b>-q</b> Quiet. Suppress output of commands and responses.</p> <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p> <h2>AUTHORS</h2>
<p>Adam Laurie &lt;adam@algroup.co.uk&gt;</p>
<p>This manual page was written by Adam Laurie &lt;adam@algroup.co.uk&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
