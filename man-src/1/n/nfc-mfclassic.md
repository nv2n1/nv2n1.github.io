---
title: "nfc-mfclassic(1)"
name: "nfc-mfclassic"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-mfclassic/"
description: "nfc-mfclassic – MIFARE Classic command line tool"
---

<p>nfc-mfclassic – MIFARE Classic command line tool</p> <h2>SYNOPSIS</h2>
<pre><code>nfc-mfclassic f|r|R|w|W a|A|b|B u|U&lt;uid&gt; DUMP [ KEYS [f] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>nfc-mfclassic</b> is a MIFARE Classic tool that allow to read or write <i>DUMP</i> file using MIFARE keys provided in <i>KEYS</i> file.</p>
<p>MIFARE Classic tag is one of the most widely used RFID tags.</p>
<p>The firmware in the NFC controller supports authenticating, reading and writing to/from MIFARE Classic tags. This tool demonstrates the speed of this library and its ease-of-use. It's possible to read and write the complete content of a MIFARE Classic 4KB tag within 1 second. It uses a binary MIFARE Dump file (MFD) to store the keys and data for all sectors.</p>
<p>Be cautious that some parts of a MIFARE Classic memory are used for r/w access of the rest of the memory, so please read the tag documentation before experimenting too much!</p>
<p>The <b>f</b> option to format the card will reset all keys to FFFFFFFFFFFF, all data to 00 and all ACLs to default.</p>
<p>The <b>W</b> option allows writing of special MIFARE cards that can be 'unlocked' to allow block 0 to be overwritten. This includes UID and manufacturer data. Take care when amending UIDs to set the correct BCC (UID checksum). Currently only 4 byte UIDs are supported.</p>
<p>Similarly, the <b>R</b> option allows an 'unlocked' read. This bypasses authentication and allows reading of the Key A and Key B data regardless of ACLs.</p>
<p>R/W errors on some blocks can be either considered as critical or ignored. To halt on first error, specify keys with lowercase ( <b>a</b> or <b>b</b> ). To ignore such errors, use uppercase ( <b>A</b> or <b>B</b> ).</p>
<p>When using multiple tags infront of a reader, the <b>U</b> option can be used to supply the UID of tag to be read or written. Append the hexadecimal UID to the U option. For example U01ab23cd for the 4 byte UID 0x01 0xab 0x23 0xcd. Using the <b>u</b> parameter instead will use whatever libnfc decides which generally is the lowest UID.</p>
<p>*** Note that <b>W</b> and <b>R</b> options only work on special versions of MIFARE 1K cards (Chinese clones).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>f</b> | <b>r</b> | <b>R</b> | <b>w</b> | <b>W</b></dt> 
<dd>Perform format ( <b>f</b> ) or read from ( <b>r</b> ) or unlocked read from ( <b>R</b> ) or write to ( <b>w</b> ) or unlocked write to ( <b>W</b> ) card.</dd> 
<dt><b>a</b> | <b>A</b> | <b>b</b> | <b>B</b></dt> 
<dd>Use A or B MIFARE keys. Halt on errors ( <b>a</b> | <b>b</b> ) or tolerate errors ( <b>A</b> | <b>B</b> ).</dd> 
<dt><b>u</b> | <b>U</b></dt> 
<dd>Use the default UID ( <b>u</b> ) or supply a valid 4 byte UID ( <b>U&lt;uid&gt;</b> ).</dd> 
<dt><i>DUMP</i></dt> 
<dd>MiFare Dump (MFD) used to write (card to MFD) or (MFD to card)</dd> 
<dt><i>KEYS</i></dt> 
<dd>MiFare Dump (MFD) that contains the keys (optional). Data part of the dump is ignored.</dd> 
<dt><b>f</b></dt> 
<dd>Force using the keyfile <i>KEYS</i> even if UID does not match (optional).  </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p>
 <h2>AUTHORS</h2>
<p>Adam Laurie &lt;adam@algroup.co.uk&gt;, <br/> Roel Verdult &lt;roel@libnfc.org&gt;, <br/> Romain Tartière &lt;romain@libnfc.org&gt;, <br/> Romuald Conty &lt;romuald@libnfc.org&gt;.</p>
<p>This manual page was written by Romuald Conty &lt;romuald@libnfc.org&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
