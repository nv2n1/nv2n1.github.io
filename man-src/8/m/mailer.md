---
title: "mailer(8)"
name: "mailer"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mailer/"
description: "mailer – script to warn users about their weak passwords"
---

<p>mailer – script to warn users about their weak passwords</p> <h2>SYNOPSIS</h2>
<pre><code>mailer password-files</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>mailer</b> command, which is part of the john package. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. <b>john</b>, better known as John the Ripper, is a tool to find weak passwords of users in a server. <br/> The <b>mailer</b> tool is useful to inform users which have been found to be using weak passwords by mail.</p>
<p>You should edit the message mailer will send to the users, but remember to copy the script to a safe place before editing it, as it's generally a bad idea to modify things living in /usr.</p> <h2>SEE ALSO</h2>
<p><b>john</b>(8), <b>unafs</b>(8), <b>unique</b>(8), <b>unshadow</b>(8).</p>
<p>The programs are documented fully by John's documentation, which should be available in <i>/usr/share/doc/john</i> or other location, depending on your system.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jordi Mallach &lt;jordi@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). <br/> John the Ripper and mailer were written by Solar Designer &lt;solar@openwall.com&gt;. The complete list of contributors can be found in the CREDITS file in the documentation directory.</p>
