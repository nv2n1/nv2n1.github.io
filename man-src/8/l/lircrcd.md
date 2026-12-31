---
title: "lircrcd(8)"
name: "lircrcd"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lircrcd/"
description: "lircrcd – Synchronize lircrc state among client applications."
---

<p><b>lircrcd</b> - Synchronize lircrc state among client applications.</p> <h2>SYNOPSIS</h2>
<pre><code>lircrcd [options] config-file</code></pre><h2>DESCRIPTION</h2>
<p><b>lircrcd</b> reads the given .lircrc config file and synchronises the mode that the LIRC clients such as <b><a href="/docs/linux/man/1-irexec/">irexec</a>(1)</b>, <b><a href="/docs/linux/man/1-irxevent/">irxevent</a>(1)</b>, etc., are in. Using <b>lircrcd</b> has to be explicitly enabled in the lircrc config file by adding the following line at the beginning of the file:</p>
<dl> 
 
<dd>lircrc_class default</dd>
</dl>
<p>This must be done at the top-level file, not an included one. The lircrc_class string (here &quot;default&quot;) could actually be anything; clients using the same string in their lircrc will be synchronized.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Display version.</dd> 
<dt><b>-p, --permission=</b><i>mode</i></dt> 
<dd>The --permission option gives the file permission of the Unix domain socket lircrcd creates on startup in octal representation. Read the documentation for chmod for further details. If no --permission option is given when the socket is created the default is to give only the user owning the file read and write permissions (0600 in octal representation).</dd> 
<dt><b>-o, --output=</b><i>socket</i></dt> 
<dd>With the --output option you can select the Unix domain socket, which lircrcd will create. The default is to create a socket in VARRUNDIR (/var/run/lirc), see FILES.  </dd>
</dl> <h2>SOCKET PROTOCOL</h2>
<p>lircrcd syntactically uses the same protocol as lircd described in the <a href="/docs/linux/man/8-lircd/">lircd</a>(8) manpage. It supports the following commands:</p>

<dl> 
<dt><b>IDENT <i>ident</i></b></dt> 
<dd>Each program connecting to lircrcd identifies itself using this program. <i>ident</i> is the string that is used in the <i>Prog = </i> token inside the .lircrc file.  </dd> 
<dt><b>CODE <i>code</i></b></dt> 
<dd>When the client receives the code string from lircd it will send it to lircrcd and will receive back the applicable config string from the .lircrc config file. It should resend the CODE command until nothing is returned back which means that nothing (more) should happen in response to <i>code</i>. This command is used each time the lirc_code2char() function is called by a client.  </dd> 
<dt><b>GETMODE</b></dt> 
<dd>lircrcd will return the current mode string.   </dd> 
<dt><b>SETMODE <i>mode</i></b></dt> 
<dd>lircrcd will set the actual mode, reflecting a mode in the .lircrc file.  </dd>
</dl> <h2>FILES</h2>
<p>lircrcd creates its socket(s) in the VARRUNDIR directory (/var/run/lirc). The socket basename includes the user UID and the string from the lircrc_class option.</p> <h2>SEE ALSO</h2>
<p>The documentation for <b>lirc</b> is maintained as html pages. They are located under html/ in the documentation directory.</p>
