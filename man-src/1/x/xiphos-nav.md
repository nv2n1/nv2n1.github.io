---
title: "xiphos-nav(1)"
name: "xiphos-nav"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xiphos-nav/"
description: "xiphos-nav – Navigating Xiphos to a verse reference"
---

<p>xiphos-nav – Navigating Xiphos to a verse reference</p> <h2>SYNOPSIS</h2>
<pre><code>xiphos-nav URL</code></pre><h2>DESCRIPTION</h2>
<p><b>xiphos-nav</b> is a command line utility which induce Xiphos to react to a URL request using dbus. Invoke it as e.g. 'xiphos-nav sword://ESV/Gen.1.1'. Normal use is that it's used as your desktop environment's handler for sword:// URLs. If dbus access attempt fails, it concludes that Xiphos is not running and starts a new Xiphos with that URL. With this, you can click URLs of that sort in web pages and so forth, and Xiphos will be navigated for you. The dbus interface also supports a search interface, used by bibledit.</p>
 <h2>BUGS</h2>
<p>Please report bugs online at: https://github.com/crosswire/xiphos/issues</p>
 <h2>AUTHOR</h2>
<p><b>xiphos-nav</b> was written by the Xiphos Developer Team. &lt;xiphos-devel@crosswire.org&gt;</p>
