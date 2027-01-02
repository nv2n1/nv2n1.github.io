---
title: "openvpn3-desktop-session-watcher(1)"
name: "openvpn3-desktop-session-watcher"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-desktop-session-watcher/"
description: "openvpn3-desktop-session-watcher – OpenVPN 3 Desktop Session Watcher"
---

<p>openvpn3-desktop-session-watcher - OpenVPN 3 Desktop Session Watcher</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3-desktop-session-watcher
systemctl --user {start,status,stop,enable,disable} openvpn3-desktop-session-watcher.service</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple utility for graphical desktop users which will issue a notification event when VPN sessions are started, stopped or otherwise changes status. If the VPN session requires a web-based authentication, the URL for the authentication is made easily available in the desktop notification.</p>
<p>A <i>systemd</i> user service unit is provided as well, to start this session watcher automatically during the desktop login.</p>
<p>To start the session watcher at login:</p> 
<pre>$ systemctl --user enable --now openvpn3-desktop-session-watcher.service
</pre>
<p>To stop starting the session watcher at login:</p> 
<pre>$ systemctl --user disable --now openvpn3-desktop-session-watcher.service
</pre>
