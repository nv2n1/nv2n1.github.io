---
title: "usbauth-npriv(1)"
name: "usbauth-npriv"
section: "1"
letter: "u"
url: "/docs/linux/man/1-usbauth-npriv/"
description: "usbauth-notifier – Notifier for USB Firewall to use with desktop environments"
---

<p>usbauth-notifier – Notifier for USB Firewall to use with desktop environments</p>
 <h2>SYNOPSIS</h2>
<pre><code>usbauth-notifier</code></pre><h2>DESCRIPTION</h2>
<p>This program is installed with SUID bit set. The usbauth-notifier will call it to call usbauth firewall with superuser rights.</p>
<p>Example call: <br/> usbauth-npriv allow/deny DEVNUM PATH</p>
<p>This program calls then: <br/> /usr/sbin/usbauth allow/deny DEVNUM PATH <br/> but only if the caller is <br/> /usr/bin/usbauth-notifier</p>
