---
title: "ucimf_start(1)"
name: "ucimf_start"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ucimf_start/"
description: "ucimf_start – libucimf unicode console input method framework starter"
---

<p>ucimf_start – libucimf unicode console input method framework starter</p> <h2>SYNOPSIS</h2>
<pre><code>ucimf_start</code></pre><h2>DESCRIPTION</h2>
<p><b>ucimf_start</b> is an assistant program to help setting up ucimf and start consle terminal program.</p> <h2>NOTICE</h2>
<p><b>ucimf_start</b> needs to be set setuid to root (and setgid to utmp) to be functional, otherwise users cannot use keyboard shortcut in fbterm because Debian does not install fbterm with setuid by default.</p>
<p>setuid to root could probably <b>do harm to your security</b>, so set it at your own risk. If you run FbTerm, use <i>fbterm -i fbterm_ucimf</i> to start it instead.</p>
<p><b>ucimf</b> needs to run under an UTF-8 consle environment, please use <b>locale -a</b> to see the UTF-8 locales that your system is supported and use command like <b>export LC_ALL=zh_CN.UTF-8</b> to set up the locale.</p> <h2>SEE ALSO</h2>
<p><b>ucimf</b>(1), <b>ucimf_keyboard</b>(1), <b>ucimf.conf</b>(5).</p> <h2>AUTHOR</h2>
<p>libucimf was written by Chun-Yu Lee (Mat) &lt;MatLinuxer2@gmail.com&gt; and Jim Huang &lt;jserv.tw@gmail.com&gt;.</p>
<p>This manual page was written by Aron Xu &lt;happyaron.xu@gmail.com&gt;, for the Debian project (and may be used by others).</p>
