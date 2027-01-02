---
title: "nfc-mfultralight(1)"
name: "nfc-mfultralight"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-mfultralight/"
description: "nfc-mfultralight – MIFARE Ultralight command line tool"
---

<p>nfc-mfultralight – MIFARE Ultralight command line tool</p> <h2>SYNOPSIS</h2>
<pre><code>nfc-mfultralight r|w DUMP</code></pre><h2>DESCRIPTION</h2>
<p><b>nfc-mfultralight</b> is a MIFARE Ultralight tool that allows one to read or write a tag data to/from a <i>DUMP</i> file.</p>
<p>MIFARE Ultralight tag is one of the most widely used RFID tags for ticketing application. It uses a binary Mifare Dump file (MFD) to store data for all sectors.</p>
<p>Be cautious that some parts of a Ultralight memory can be written only once and some parts are used as lock bits, so please read the tag documentation before experimenting too much!</p>
<p>To set the UID of a special writeable UID card, edit the first 7 bytes of a dump file and then write it back, answering 'Y' to the question 'Write UID bytes?'.</p>
 <h2>OPTIONS</h2>
<p><b>r</b> | <b>w</b> Perform read from ( <b>r</b> ) or write to ( <b>w</b> ) card.</p>
<dl> 
<dt><i>DUMP</i></dt> 
<dd>MiFare Dump (MFD) used to write (card to MFD) or (MFD to card)  </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p>
 <h2>AUTHORS</h2>
<p>Roel Verdult &lt;roel@libnfc.org&gt;, <br/> Romuald Conty &lt;romuald@libnfc.org&gt;.</p>
<p>This manual page was written by Romuald Conty &lt;romuald@libnfc.org&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
