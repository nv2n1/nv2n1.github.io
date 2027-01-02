---
title: "sdram(1)"
name: "sdram"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdram/"
description: "sdram – Atheros SDRAM Configuration File Generator"
---

<p>sdram – Atheros SDRAM Configuration File Generator</p>
 <h2>SYNOPSIS</h2>
<pre><code>sdram</code></pre><h2>DESCRIPTION</h2>
<p>The Atheros SDRAM Configuration File Generator creates two INT6300 SDRAM configuration files in the current working folder. Either of them may be used as the argument for the <b>int6kf</b> <b>-C</b> option when initializing INT6300 devices. Read the <b>int6kf</b> man page for more information.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>BACKGROUND</h2>
<p>Configuration files for the Linux Toolkit have <b>.cfg</b> extensions and consist of 32 binary bytes plus a 32 bit checksum. They are difficult to modify but easy to verify. The format requires no conversion on input or output and, consequently, it is preferred to that used by the Windows Device Manager.</p>

<p>Configuration files for the Windows Device Manager have <b>.config</b> extensions and consist of 64 hexadecimal ASCII characters. They are easily modified using a text editor but cannot be easily validated. They require ASCII to binary conversion on input and binary to ASCII conversion on output. Read the <b>config2cfg</b> man page for more information.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>There are no options.</dt> 

</dl> <h2>EXAMPLES</h2>
<p>The following example writes two files, <b>sdram16mb.cfg</b> and <b>sdram64.cfg</b>, in the current working folder. They will replace any existing files having the same names.</p>

<p> <br/> # sdram <br/> writing sdram16mb.cfg <br/> writing sdram64mb.cfg</p>
 <h2>DISCLAIMER</h2>
<p>The SDRAM file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to change the file structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>config2cfg</b>(<b>1</b>), <b>int6kf</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
