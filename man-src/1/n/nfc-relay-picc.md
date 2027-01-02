---
title: "nfc-relay-picc(1)"
name: "nfc-relay-picc"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-relay-picc/"
description: "nfc-relay-picc – Relay demonstration tool for ISO14443-4"
---

<p>nfc-relay-picc – Relay demonstration tool for ISO14443-4</p> <h2>SYNOPSIS</h2>
<pre><code>nfc-relay-picc</code></pre><h2>DESCRIPTION</h2>
<p><b>nfc-relay-picc</b></p>
<p>This tool requires two NFC devices. One device (configured as target) will emulate an ISO/IEC 14443-4 type A tag, while the second device (configured as initiator) will act as a reader. The genuine tag can be placed on the second device (initiator) and the tag emulator (target) can be placed close to the original reader. All communication is now relayed and shown in the screen on real-time.</p>
<p>tag &lt;---&gt; initiator (relay) &lt;---&gt; target (relay) &lt;---&gt; original reader</p>
 <h2>OPTIONS</h2>
<p><b>-h</b> <br/> Help <br/> List options</p>
<p><b>-q</b> <br/> Quiet mode <br/> Suppress printing of relayed data (improves timing)</p>
<p><b>-t</b> <br/> Target mode only (to be used on reader side) <br/> Commands are sent to file descriptor 4 <br/> Responses are read from file descriptor 3</p>
<p><b>-i</b> <br/> Initiator mode only (to be used on tag side) <br/> Commands are read from file descriptor 3 <br/> Responses are sent to file descriptor 4</p>
<p><b>-s</b> <br/> Swap roles of found devices <br/> Usually the first found device is used as target (emulator) and the second <br/> as initiator (reader). Using this option these roles are inversed.</p>
<p><b>-n</b> <i>N</i> <br/> Adds a waiting time of <i>N</i> seconds (integer) in the loop</p>
 <h2>EXAMPLES</h2>
<p>Basic usage:</p>
<p> <br/> <b>nfc-relay-picc</b></p>
<p>Remote relay over TCP/IP:</p>
<p> <br/> <b>socat</b> <br/> TCP-LISTEN:port,reuseaddr <br/> &quot;EXEC:<b>nfc-relay-picc -i</b>,fdin=3,fdout=4&quot; <br/> <b>socat</b> <br/> TCP:remotehost:port <br/> &quot;EXEC:<b>nfc-relay-picc -t</b>,fdin=3,fdout=4&quot;</p>
 <h2>NOTES</h2>
<p>There are some differences with <b>nfc-relay</b>:</p>
<p>This example only works with PN532 because it relies on its internal handling of ISO14443-4 specificities.</p>
<p>Thanks to this internal handling &amp; injection of WTX frames, this example works on readers very strict on timing.</p>
 <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p>
<p>This manual page is licensed under the terms of the GNU GPL (version 2 or later).</p>
