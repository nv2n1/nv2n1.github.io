---
title: "ctrlaltdel(8)"
name: "ctrlaltdel"
section: "8"
letter: "c"
url: "/docs/linux/man/8-ctrlaltdel/"
description: "ctrlaltdel – set the function of the Ctrl-Alt-Del combination"
---

<p>ctrlaltdel – set the function of the Ctrl-Alt-Del combination</p> <h2>SYNOPSIS</h2>
<pre><code>ctrlaltdel hard|soft</code></pre><h2>DESCRIPTION</h2>
<p>Based on examination of the <i>linux/kernel/reboot.c</i> code, it is clear that there are two supported functions that the &lt;Ctrl-Alt-Del&gt; sequence can perform.</p>
<p><b>hard</b></p>
<p>Immediately reboot the computer without calling <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2) and without any other preparation. This is the default.</p>
<p><b>soft</b></p>
<p>Make the kernel send the <b>SIGINT</b> (interrupt) signal to the <b>init</b> process (this is always the process with PID 1). If this option is used, the <b><a href="/docs/linux/man/8-init/">init</a></b>(8) program must support this feature. Since there are now several <b><a href="/docs/linux/man/8-init/">init</a></b>(8) programs in the Linux community, please consult the documentation for the version that you are currently using.</p>
<p>When the command is run without any argument, it will display the current setting.</p>
<p>The function of <b>ctrlaltdel</b> is usually set in the <i>/etc/rc.local</i> file.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>FILES</h2>
<p><i>/etc/rc.local</i></p> <h2>AUTHORS</h2>
<p><i>Peter Orbaek</i> &lt;poe@daimi.aau.dk&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-init/">init</a></b>(8), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>ctrlaltdel</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
