---
title: "pn53x-tamashell(1)"
name: "pn53x-tamashell"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pn53x-tamashell/"
description: "pn53x-tamashell – PN53x TAMA communication demonstration shell"
---

<p>pn53x-tamashell – PN53x TAMA communication demonstration shell</p> <h2>SYNOPSIS</h2>
<pre><code>pn53x-tamashell [script]</code></pre><h2>DESCRIPTION</h2>
<p><b>pn53x-tamashell</b> is a simple interactive tool to send so called TAMA commands and receive the answers. TAMA refers to the command set supported by the PN53x family. Messages are binary and the shell expects hexadecimal notation. TAMA commands and responses prefixes (0xD4/0xD5), CRC and any framing above are handled transparently.</p>
<p>You can use the shell interactively (with readline support) or you can write your own script file consisting in commands and comments (anything that starts with &quot;;&quot;, &quot;#&quot; or &quot;//&quot;). Spaces are ignored and can be used for readability.</p>
<p>Shebang is supported, simply start your script with: <br/> #!/usr/bin/env <b>pn53x-tamashell</b></p>
 <h2>COMMANDS</h2>
<p><i>p N</i> to introduce a pause of N milliseconds.</p>
<p><i>q</i> or <i>Ctrl-d</i> to quit.</p>
 <h2>EXAMPLES</h2>
<p>GetFirmware command is D4 02, so one has just to send the command &quot;02&quot;:</p>
<p> <br/> $ <b>pn53x-tamashell</b> <br/> Connected to NFC reader: SCM Micro/SCL3711-NFC&amp;RW - PN533 v2.7 (0x07) <br/> &gt; 02 <br/> Tx: 02 <br/> Rx: 33 02 07 07 <br/> &gt; 40 <br/> Tx: 40 <br/> Rx: Command Not Acceptable <br/> &gt; q <br/> Bye!</p>
<p>Same thing, with a script:</p>
<p> <br/> $ <b>pn53x-tamashell</b> &lt;&lt; EOF <br/> // This is a comment <br/> 02 // GetFirmware <br/> 40 // Command with missing arguments <br/> EOF</p>
<p> <br/> Connected to NFC reader: SCM Micro/SCL3711-NFC&amp;RW - PN533 v2.7 (0x07) <br/> &gt; // This is a comment <br/> &gt; 02 // GetFirmware <br/> Tx: 02 <br/> Rx: 33 02 07 07 <br/> &gt; 40 // Command with missing arguments <br/> Tx: 40 <br/> Rx: Command Not Acceptable <br/> &gt; Bye!</p>
 <h2>OPTIONS</h2>
<p><i>script</i> Script file with tama commands</p>
 <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p>
<p>This manual page is licensed under the terms of the GNU GPL (version 2 or later).</p>
