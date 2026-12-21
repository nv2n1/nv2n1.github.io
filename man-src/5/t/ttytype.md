---
title: "ttytype(5)"
name: "ttytype"
section: "5"
letter: "t"
url: "/docs/linux/man/5-ttytype/"
description: "ttytype – terminal device to default terminal type mapping"
---

<p>ttytype – terminal device to default terminal type mapping</p> <h2>DESCRIPTION</h2>
<p>The <i>/etc/ttytype</i> file associates <b><a href="/docs/linux/man/5-termcap/">termcap</a></b>(5) and <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5) terminal type names with tty lines. Each line consists of a terminal type, followed by whitespace, followed by a tty name (a device name without the <i>/dev/</i> prefix).</p>
<p>This association is used by the program <b><a href="/docs/linux/man/1-tset/">tset</a></b>(1) to set the environment variable <b>TERM</b> to the default terminal name for the user's current tty.</p>
<p>This facility was designed for a traditional time-sharing environment featuring character-cell terminals hardwired to a UNIX minicomputer. It is little used on modern workstation and personal UNIX systems.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/ttytype</i></dt> 
<dd>the tty definitions file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A typical <i>/etc/ttytype</i> is:</p>

<pre>con80x25 tty1
vt320 ttys0
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-termcap/">termcap</a></b>(5), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5), <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8), <b><a href="/docs/linux/man/8-mingetty/">mingetty</a></b>(8)</p>
