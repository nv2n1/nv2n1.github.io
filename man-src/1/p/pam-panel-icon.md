---

title: "pam-panel-icon(1)"
name: "pam-panel-icon"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pam-panel-icon/"
description: "pam-panel-icon – A notification area indicator of pam_timestamp status"
---

<p>pam-panel-icon – A notification area indicator of pam_timestamp status</p> <h2>SYNOPSIS</h2>
<pre><code>pam-panel-icon</code></pre><h2>DESCRIPTION</h2>
<p><b>pam-panel-icon</b> should be automatically started when starting an X11 desktop environment. For example, in GNOME <b>gnome-session</b> should be configured to start <b>pam-panel-icon</b>. In a properly configured system it should never be necessary to start <b>pam-panel-icon</b> manually.</p>
<p><b>pam-panel-icon</b> uses <b><a href="/docs/linux/man/8-pam_timestamp_check/">pam_timestamp_check</a></b>(8) to watch the <b>pam_timestamp</b> timestamp status. If the <b>pam_timestamp</b> authorization is active, allowing an unprivileged user to temporarily authenticate as the <b>root</b> user without providing a password, an icon in the notification area of the panel is displayed. The icon allows dropping the authorization immediately.</p>
 <h2>EXIT STATUS</h2>
<p>Ordinarily, <b>pam-panel-icon</b> keeps running until the X11 desktop session ends, and then returns 0. <b>pam-panel-icon</b> only returns with non-zero status on unexpected error.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/sbin/pam_timestamp_check</b></dt> 
<dd>A hard-coded location of the <b>pam_timestamp_check</b> executable.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pam_timestamp/">pam_timestamp</a></b>(8), <b><a href="/docs/linux/man/8-pam_timestamp_check/">pam_timestamp_check</a></b>(8)</p>
