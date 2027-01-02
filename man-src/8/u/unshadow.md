---
title: "unshadow(8)"
name: "unshadow"
section: "8"
letter: "u"
url: "/docs/linux/man/8-unshadow/"
description: "unshadow – combines passwd and shadow files"
---

<p>unshadow – combines passwd and shadow files</p> <h2>SYNOPSIS</h2>
<pre><code>unshadow password-file shadow-file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>unshadow</b> command, which is part of the john package. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. <b>john</b>, better known as John the Ripper, is a tool to find weak passwords of users in a server.</p>
<p>The <b>unshadow</b> tool combines the passwd and shadow files so John can use them. You might need this since if you only used your shadow file, the GECOS information wouldn't be used by the &quot;single crack&quot; mode, and also you wouldn't be able to use the '-shells' option. On a normal system you'll need to run unshadow as root to be able to read the shadow file.</p> <h2>SEE ALSO</h2>
<p><b>john</b>(8), <b>mailer</b>(8), <b>unafs</b>(8), <b>unique</b>(8).</p>
<p>The programs are documented fully by John's documentation, which should be available in <i>/usr/share/doc/john</i> or other location, depending on your system.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jordi Mallach &lt;jordi@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). <br/> John the Ripper and mailer were written by Solar Designer &lt;solar@openwall.com&gt;. The complete list of contributors can be found in the CREDITS file in the documentation directory.</p>
