---
title: "check-diskfree(8)"
name: "check-diskfree"
section: "8"
letter: "c"
url: "/docs/linux/man/8-check-diskfree/"
description: "check-free – check for mounted filesystems nearing capacity"
---

<p>check-free – check for mounted filesystems nearing capacity</p> <h2>SYNOPSIS</h2>
<pre><code>check-diskfree</code></pre><h2>DESCRIPTION</h2>
<p>The <b>check-diskfree</b> is a plugin run by the <b>checksecurity</b> command. It scans mounted filesystems and allows alerts to be sent when usage exceeds a given threshold. This is a plugin which is invoked by <b>checksecurity (8)</b> if enabled.</p>
 <h2>CONFIGURATION</h2>
<p>The <b>check-diskfree.conf</b> file defines the configuration variable: <b>CHECK_DISK_PERCENT</b> which is described below.</p>
<p>The <b>CHECK_DISK_PERCENT</b> variable is the percentage full the filesystem must be before an alert is sent. Valid values are any numerical value between 1 and 100.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/checksecurity.conf</i></dt> 
<dd>Specifies whether this script is invoked</dd> 
<dt><i>/etc/checksecurity/check-diskfree.conf</i></dt> 
<dd>The configuration file.</dd>
</dl>
