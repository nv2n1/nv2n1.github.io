---
title: "checksecurity(8)"
name: "checksecurity"
section: "8"
letter: "c"
url: "/docs/linux/man/8-checksecurity/"
description: "checksecurity – Run a collection of simple system checks"
---

<p>checksecurity – Run a collection of simple system checks</p> <h2>SYNOPSIS</h2>
<pre><code>checksecurity</code></pre><h2>DESCRIPTION</h2>
<p>The <b>checksecurity</b> command runs a small collection of simple system checks which are designed to catch a few common security issues. <b>checksecurity</b> is run by <b>cron</b> in a daily basis.</p> <h2>CONFIGURATION</h2>
<p>The <b>checksecurity.conf</b> file defines several configuration variables: <b>MAILTO,</b> <b>CHECK_DISKFREE</b>, <b>CHECK_PASSWD</b> and <b>CHECK_SETUID</b> <b>LOGDIR</b>. Each is described below.</p>
<p>The checksecurity program works with a collection of plugins which are located in /usr/share/checksecurity and are configured individually by their own configuration file.</p>
<p><b>CHECK_PASSWD</b> If this is set to <b>TRUE</b> then the check-passwd script will be invoked. This script is designed to report upon system accounts which have no passwords. <b>CHECK_DISKFREE</b> If this is set to <b>TRUE</b> then the check-diskfree script will be invoked and will allow an alert to be sent if there is any mounted partition is running short on disk space. <b>CHECK_SETUID</b> If this is set to <b>TRUE</b> then the check-setuid script will be invoked, this will compare the setuid binaries upon the system to those that existed previously and show the differences.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/checksecurity.conf</i></dt> 
<dd>checksecurity configuration file  </dd>
</dl> <h2>SEE-ALSO</h2>
<p>See also <b>check-diskfree</b>(8), <b>check-setuid</b>(8), <b>check-passwd</b>(8) and <b>check-iptables-logs</b>(8)</p>
