---
title: "gereal.conf(5)"
name: "gereal-conf"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gereal-conf/"
description: "gereal.conf – configuration file for the gereal serial console manager"
---

<p>gereal.conf – configuration file for the gereal serial console manager</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/gereal/gereal.conf</code></pre><h2>DESCRIPTION</h2>
<p><b>gereal.conf</b> is a YAML configuration file describing serial console sessions managed by <b>gereal</b>(8).</p>
<p>The file defines global defaults and a list of individual sessions. For each session, a systemd service is generated automatically by <b>gereal-generator</b>(8).</p>
 <h2>FILE FORMAT</h2>
<p>The configuration file is written in YAML and consists of two top-level keys:</p>

<dl> 
<dt><b>defaults</b></dt> 
<dd>A mapping of default values applied to all sessions unless overridden.  </dd> 
<dt><b>sessions</b></dt> 
<dd>A list of session definitions.  </dd>
</dl>
<p>Both sections can contain the same keys. A key given in the <b>defaults</b> section constitutes the default value for a key that is not given in the configuration of a certain section.</p>
<p>Each entry in <b>sessions</b> describes one serial console session.</p>
<p>The following keys are supported:</p>

<dl> 
<dt><b>baudrate</b></dt> 
<dd>Baud rate for the serial connection. Mandatory.  </dd> 
<dt><b>device</b></dt> 
<dd>Path to the serial device (for example, <i>/dev/ttyUSB0</i>). Mandatory.  </dd> 
<dt><b>enable</b></dt> 
<dd>Boolean value indicating whether the session should be enabled automatically at boot. Default: False.  </dd> 
<dt><b>group</b></dt> 
<dd>Group under which the session runs. Mandatory.  </dd> 
<dt><b>name</b></dt> 
<dd>Logical name of the session. This is used to construct the systemd unit name and screen session name. Mandatory.  </dd> 
<dt><b>screenrc</b></dt> 
<dd>Optional path to a screen configuration file for this session. Default: /etc/gereal/gereal-&lt;name&gt; if the file exists, otherwise /etc/gereal/screenrc  </dd> 
<dt><b>user</b></dt> 
<dd>User account under which the session runs. Mandatory.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>defaults:
  baudrate: 115200
  user: _gereal
  group: dialout
sessions:
  - name: router
    device: /dev/ttyUSB0
    baudrate: 9600
    enable: true</pre>
 <h2>NOTES</h2>
<p>After modifying <b>gereal.conf</b>, a <b>systemctl daemon-reload</b> is required to regenerate systemd units.</p>
<p>If the configured user or group does not exist, the corresponding systemd service will not be generated.</p>
 <h2>SEE ALSO</h2>
<p><b>gerealctl</b>(1), <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1), <b><a href="/docs/linux/man/7-systemd-generator/">systemd.generator</a></b>(7), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Marc Haber &lt;mh+debian-packages@zugschlus.de&gt;</p>
