---
title: "ayatana-webmail-clear(1)"
name: "ayatana-webmail-clear"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ayatana-webmail-clear/"
description: "ayatana-webmail-clear – Webmail Integration into your Desktop"
---

<p>ayatana-webmail-clear – Webmail Integration into your Desktop</p> <h2>SYNOPSIS</h2>
<pre><code>ayatana-webmail-clear
[ options ]</code></pre><h2>DESCRIPTION</h2>
<p>Ayatana Webmail is an application that integrates your webmail into MATE, Xfce, LXDE and other environments. For further details see the <b>ayatana-webmail</b>(1) man page.</p>
<p>The <b>ayatana-webmail-clear</b> executable is an internal tool of <b>ayatana-webmail</b>, does not have any command line options and should only be used from the command line, if you know what you are doing.</p>
<p><b>ayatana-webmail-clear</b> is called internally by the <b>ayatana-webmail</b> app to perform the &quot;Mark all as read&quot; action just as the &quot;Clear&quot; menu item would do in the &quot;messages&quot; indicator. The message status update on the IMAP server does not happen immediately, but only the next time the IMAP server checks in (usually within 10-20 minutes).</p> <h2>SEE ALSO</h2>
<p>ayatana-webmail(1), ayatana-webmail-reset(1), ayatana-webmail-settings(1), ayatana-webmail-url(1)</p> <h2>AUTHOR</h2>
<p>This manual has been written for the Ayatana Indicators project by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt;.</p>
