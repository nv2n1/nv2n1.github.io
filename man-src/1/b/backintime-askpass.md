---
title: "backintime-askpass(1)"
name: "backintime-askpass"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backintime-askpass/"
description: "backintime-askpass – Helper tool for *Back In Time*"
---

<p>backintime-askpass – Helper tool for *Back In Time*</p> <h2>SYNOPSIS</h2>
<pre><code>backintime-askpass</code></pre><h2>DESCRIPTION</h2>
<p>This utility is a helper tool used to provide passwords to ssh, sshfs, and encfs via standard input. Configuration options are read from environment variables. It is not intended for direct end-user interaction and is primarily used by <b>backintime</b> (1).</p>
<p>For more information about <b>Back In Time</b>, see <b>backintime</b> (1).</p> <h2>ENVIRON</h2>
<p><b>ASKPASS_PROFILE_ID</b></p>
<p>Back In Time Profile-ID.</p>
<p><b>ASKPASS_MODE</b></p>
<p>Backup mode (or backend). Take a look at <b>backintime-config</b>(1), section <i>profile&lt;N&gt;.snapshots.mode</i>.</p>
<p><b>ASKPASS_TEMP</b></p>
<p>Temp FIFO socket used to pipe the password.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-backintime/">backintime</a></b>(1), <b>backintime-qt</b>(1), <b>backintime-config</b>(5)</p>
<p><b>Back In Time</b> project website: <i></i> &lt;https://github.com/bit-team/backintime&gt;</p>
<p><b>Back In Time</b> mailing list: <i></i> &lt;https://mail.python.org/mailman3/lists/bit-dev.python.org&gt;</p> <h2>AUTHOR</h2>
<p><b>Back In Time</b> Team</p>
