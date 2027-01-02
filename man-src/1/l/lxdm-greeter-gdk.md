---
title: "lxdm-greeter-gdk(1)"
name: "lxdm-greeter-gdk"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxdm-greeter-gdk/"
description: "lxdm – LXDE Display Manager (Login screen)"
---

<p>lxdm – LXDE Display Manager (Login screen)</p>
 <h2>SYNOPSIS</h2>
<pre><code>lxdm [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxdm</b> is the LXDE display manager also known as login manager. It shows a graphical login screen for usernames and password and allows you to choose a desktop and language for the session. After authenticating a user it starts a session.</p>
<p>lxdm works with various desktops like LXDE, KDE and others.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>daemon mode</dd> 
<dt><b>-h</b></dt> 
<dd>help  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/var/log/lxdm.log</i></dt> 
<dd>log information</dd> 
<dt><i>/etc/lxdm/Xsession</i></dt> 
<dd>script to run as user after login of user</dd> 
<dt><i>/etc/lxdm/default.conf</i></dt> 
<dd>configuration file for lxdm. It's a symlink to the real configuration file (/etc/lxdm/lxdm.conf for standard lxdm, /etc/xdg/lubuntu/lxdm/lxdm.conf for Lubuntu). See below for details of the configuration file.  </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file is /etc/lxdm/default.conf, which is a symlink to the real configuration file. (/etc/lxdm/lxdm.conf for standard lxdm, /etc/xdg/lubuntu/lxdm/lxdm.conf for Lubuntu).</p>
<p>To update the symlink, type &quot;update-alternatives --config lxdm.conf&quot; and follow the instructions.</p>
<p><b>autologin</b></p>
<dl> 
<dt>Enable autologin if you set autologin=user, when user is your login. Disable by default, you need to uncomment the line.</dt> 
 
<dt><b>session</b></dt> 
 
<dt>Default session which will be started if &quot;Default&quot; session is provided at login. Disable by default, you need to uncomment the line.</dt> 
 
<dt><b>numlock</b></dt> 
 
<dt>Enable numlock support. Disable by default, you need to uncomment the line.</dt> 
 
<dt><b>arg</b></dt> 
 
<dt>Override arguments passed to the Xserver. Disable by default, you need to uncomment the line.</dt> 
 
<dt><b>gtk_theme</b></dt> 
 
<dt>Select the gtk theme for the greeter.</dt> 
 
<dt><b>bg</b></dt> 
 
<dt>Select the path of the background of the greeter.</dt> 
 
<dt><b>bottom_pane</b></dt> 
 
<dt>Select if the bottom panel is available. 1 to TRUE, 0 to FALSE.</dt> 
 
<dt><b>lang</b></dt> 
 
<dt>Select if the language choose if available. 1 to TRUE, 0 to FALSE.</dt> 
 
<dt><b>theme</b></dt> 
 
<dt>Select the theme for the greeter. Theme are located in /usr/share/lxdm/themes/</dt> 

</dl> <h2>AUTHORS</h2>
<p>This manual page was written by Trevor Walkley &lt;bluewater@sidux.com&gt; for the Debian Project, but may be used by others. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
