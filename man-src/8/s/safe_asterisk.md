---
title: "safe_asterisk(8)"
name: "safe_asterisk"
section: "8"
letter: "s"
url: "/docs/linux/man/8-safe_asterisk/"
description: "safe_asterisk – A wrapper to run the asterisk executable in a loop"
---

<p><b>safe_asterisk</b> – A wrapper to run the asterisk executable in a loop</p> <h2>SYNOPSIS</h2>
<pre><code>safe_asterisk [ asterisk_params ]</code></pre><h2>DESCRIPTION</h2>
<p><b>safe_asterisk</b> is a script that runs asterisk in a loop, which can be useful if you fear asterisk may crash.</p>
<p>The script does not run in the background like a standard service. Rather, it runs in its own linux virtual console (9, by default). It also uses the option '-c' of <a href="/docs/linux/man/8-asterisk/">asterisk</a>(8) to avoid detaching asterisk from that terminal.</p>
<p>safe_asterisk also runs asterisk with unlimited core file size, and thus asterisk will dump core in case of a crash.</p>
<p>To get a &quot;picture&quot; of console 9, from another terminal (e.g: from a remote shell session) you can use:</p>
<p> <br/> screendump 9</p>
<p>The init script of the Debian package should be able to run safe_asterisk as the asterisk service, if so configured. See comments in /etc/default/asterisk</p>
 <h2>FILES</h2>
<p><b>/tmp</b></p>
<p>safe_asterisk runs in that directory, rather than in / as usual.</p>
<p><b>/tmp/core</b></p>
<p>If core files were generated there, they may be</p>
<p><b>/etc/asterisk/startup.d</b></p>
<p>Files in this directory will be 'source'd by the safe_asterisk script before it starts Asterisk proper, allowing them to set additional environment variables or run any other steps that are needed for your system.</p>
 <h2>BUGS</h2>
<p>While showing the output on a console is useful, using <a href="/docs/linux/man/1-screen/">screen</a>(1) as the terminal may be better.</p>
<p>The script does not read configuration from standard location under /etc</p>
<p>It uses fixed locations under /tmp , and thus may be exposed to a symlink attacks.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-asterisk/">asterisk</a>(8), screendump(9)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Tzafrir Cohen &lt;tzafrir.cohen@xorcom.com&gt; Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
