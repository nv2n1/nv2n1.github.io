---
title: "sys.conf(5)"
name: "sys-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sys-conf/"
description: "sys.conf – nvme-stas(7) configuration file"
---

<p>sys.conf – <b>nvme-stas</b>(7) configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/stas/sys.conf</code></pre><h2>DESCRIPTION</h2>
<p>When <b>stafd</b>(8) and <b>stacd</b>(8) start up, they read the system configuration from sys.conf.</p> <h2>CONFIGURATION FILE FORMAT</h2>
<p>sys.conf is a plain text file divided into sections, with configuration entries in the style <i>key</i>=<i>value</i>. Whitespace immediately before or after the = is ignored. Empty lines and lines starting with # are ignored, which may be used for commenting.</p> <h2>OPTIONS</h2> <h3>[Host] section</h3>
<p>The following options are available in the [Host] section:</p>
<p><i>nqn=</i></p>
<p>Takes a string argument identifying the Host NQN. A value starting with file:// indicates that the Host NQN can be retrieved from a separate file. This is a mandatory parameter. Defaults to: file:///etc/nvme/hostnqn.</p>
<p><i>id=</i></p>
<p>Takes a string argument identifying the Host ID. A value starting with file:// indicates that the Host ID can be retrieved from a separate file. This is a mandatory parameter. Defaults to: file:///etc/nvme/hostid.</p>
<p><i>symname=</i></p>
<p>Takes a string argument identifying the Host symbolic name. A value starting with file:// indicates that the symbolic name can be retrieved from a separate file. This is an optional parameter. There is no default value.</p> <h2>SEE ALSO</h2>
<p><b>nvme-stas</b>(7)</p>
