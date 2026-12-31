---

title: "sddm(1)"
name: "sddm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sddm/"
description: "sddm – the simple desktop display manager"
---

<p>sddm - the simple desktop display manager</p> <h2>SYNOPSIS</h2>
<pre><code>sddm [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>sddm is a display and login manager based on Qt technologies.</p>
<p>Using QtQuick and QML, designers are given the ability to easily create pleasant, modern looking interfaces for sddm.</p>
<p>sddm runs the greeter as a system user named <b>sddm</b> whose home directory needs to be set to <b>/var/lib/sddm</b>.</p>
<p>If pam and systemd are available, the greeter will go through logind, which will give it access to drm devices.</p>
<p>Distributions without pam and systemd will need to put the <b>sddm</b> user into the <b>video</b> group, otherwise errors regarding GL and drm devices might be experienced.</p>
<p>For X11 sessions, the cookie for X authorization is written into a temporary file <i>/tmp/xauth_XXXXXX</i>, owned and only accessible by the user.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--test-mode</b></dt> 
<dd>Start daemon in test mode.</dd> 
<dt><b>--example-config</b></dt> 
<dd>Print the complete current configuration to stdout</dd> 
<dt><b>--help<i>,</i><b> -h</b></b></dt> 
<dd>Show help message and exit.</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b><b>/usr/lib/sddm/sddm.conf.d</b></b></dt> 
<dd>System configuration directory</dd> 
<dt><b><b>/etc/sddm.conf.d</b></b></dt> 
<dd>Local configuration directory</dd> 
<dt><b><b>/etc/sddm.conf</b></b></dt> 
<dd>Local configuration file for compatibility</dd> 
<dt><b><b>/usr/share/sddm/themes</b></b></dt> 
<dd>Where sddm looks for themes</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-sddm-conf/">sddm.conf</a></b>(5)</p>
<p>The full documentation for sddm is available at &lt;https://github.com/sddm/sddm&gt;</p>
