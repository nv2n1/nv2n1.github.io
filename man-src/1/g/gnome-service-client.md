---
title: "gnome-service-client(1)"
name: "gnome-service-client"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-service-client/"
description: "gnome-service-client – GNOME Service Client"
---

<p>gnome-service-client - GNOME Service Client</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-service-client [option ...] -- COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>gnome-service-client provides a way to spawn a Wayland client and optionally set a default window tag for all its windows.</p>
<p>It requires a compositor that supports the <b>org.gnome.Mutter.ServiceChannel</b> D-Bus API, such as GNOME Shell or GNOME Kiosk.</p> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p> <p>Show a help message and exit.</p><p><b>--tag</b>, <b>-t</b></p> <p>Optionally specifies the tag to set for all windows of the client.</p><h2>EXAMPLES</h2>
<p>Start the client &quot;gnome-calculator&quot; without any tag</p> 
<pre>gnome-service-client -- gnome-calculator
</pre>
<p>Start the client &quot;gnome-tour&quot; with the tag &quot;demo&quot;</p> 
<pre>gnome-service-client -t demo -- gnome-tour
</pre>
<h2>BUGS</h2>
<p>The bug tracker can be reached by visiting the website &lt;https://gitlab.gnome.org/GNOME/mutter/-/issues&gt;. Before sending a bug report, please verify that you have the latest version of gnome-shell. Many bugs (major and minor) are fixed at each release, and if yours is out of date, the problem may already have been solved.</p> <h2>ADDITIONAL INFORMATION</h2>
<p>For further information, visit the website &lt;https://gitlab.gnome.org/GNOME/mutter/-/blob/main/README.md&gt;.</p>
