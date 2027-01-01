---

title: "system-config-printer-applet(1)"
name: "system-config-printer-applet"
section: "1"
letter: "s"
url: "/docs/linux/man/1-system-config-printer-applet/"
description: "system-config-printer-applet – print job manager"
---

<p>system-config-printer-applet – print job manager</p> <h2>SYNOPSIS</h2>
<pre><code>system-config-printer-applet [--help] [--version] [--debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>system-config-printer-applet</b> is a print job manager for CUPS. Normally it will display a printer icon in the notification area, greyed out when there are no print jobs for the current user. Clicking on the icon displays a simple print job manager for cancelling or reprinting jobs.</p>
<p>To save memory, the applet waits first of all until the user has printed a job before putting the icon in the notification area. To invoke the print job manager before a job has been printed, run the applet with the <b>--no-tray-icon</b> option: a desktop file is provided for this, so that it should appear in the system menu.</p>
<p>As well as displaying a printer icon in the notification area, the applet also provides a D-BUS server for the com.redhat.PrintDriverSelection interface, to help configure a new printer when it is plugged in.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version of the applet.</p>
<p><b>--debug</b></p>
<p>Show debugging information.</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Author.</p>
