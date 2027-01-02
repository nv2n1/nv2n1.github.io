---
title: "tightvncserver(1)"
name: "tightvncserver"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tightvncserver/"
description: "vncserver – a wrapper to launch an X server for VNC."
---

<p>vncserver – a wrapper to launch an X server for VNC.</p> <h2>SYNOPSIS</h2>
<p>vncserver [:display] [-geometry widthxheight] [-depth depth] [-pixelformat rgbNNN|bgrNNN] [-name desktop-name] [ -httpport int ] [ -basehttpport int ] [ -alwaysshared ] [ -nevershared ] [Xvnc-options...]</p><dl> 
<dt><b>vncserver</b> [ -clean ] -kill :<i>display</i></dt> 
 
<dt><b>vncserver</b> -help</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>vncserver</b> is a wrapper script for <b>Xvnc</b>, the free X server for VNC (Virtual Network Computing). It provides all capabilities of a standard X server, but does not connect to a display for itself. Instead, <b>Xvnc</b> creates a virtual desktop you can view or control remotely using a VNC viewer.</p> <h2>OPTIONS</h2>
<p>You can add <b>Xvnc</b> options at the command line. They will be added to the invocation of Xvnc without changes. The options provided by the <b>vncserver</b> itself are as follows:</p>
<dl> 
<dt><b>:</b><i>display</i></dt> 
<dd>The display number to use. If omitted, the next free display number is used.</dd> 
<dt><b>-geometry</b> <i>width</i><b>x</b><i>height</i></dt> 
<dd>Set desktop width and height.</dd> 
<dt><b>-depth</b> <i>depth</i></dt> 
<dd>Set the colour depth of the visual to provide, in bits per pixel. Must be a value between 8 and 32.</dd> 
<dt><b>-pixelformat</b> <b>rgb</b><i>NNN</i>|<b>bgr</b><i>NNN</i></dt> 
<dd>Set colour format for pixels representation. The viewer can do the conversion to any other pixel format, but it is faster if the depth and pixel format of the server is the same as the equivalent values on the viewer display.</dd> 
<dt><b>-name</b> <i>string</i></dt> 
<dd>This specifies the name of the desktop.</dd> 
<dt><b>-clean</b></dt> 
<dd>This option can be used in conjunction with</dd> 
<dt><b>-kill</b> <b>:</b><i>display</i></dt> 
<dd>Stops the session running on the specified display.</dd> 
<dt><b>-nevershared</b></dt> 
<dd>Never allow shared desktops.</dd> 
<dt><b>-alwaysshared</b></dt> 
<dd>Always allow shared desktops.</dd> 
<dt><b>-basehttpport int</b></dt> 
<dd>The base http port to use for the java client applet (you have to install the tightvnc-java package to make this work). The real port number will be port = base + display num.</dd> 
<dt><b>-httpport int</b></dt> 
<dd>The http port to use for the java client applet (you have to install the tightvnc-java package to make this work).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints a short usage notice to stderr.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>vncserver</b></dt> 
<dd>Invokes <b>Xvnc</b> on the next available display and with suitable defaults.</dd> 
<dt><b>vncserver</b> <i>:1</i></dt> 
<dd>Invokes <b>Xvnc</b> on display :1.</dd> 
<dt><b>vncserver</b> <i>-geometry 800x600 -depth 16 :1</i></dt> 
<dd>Invokes <b>Xvnc</b> on display :1 with desktop size of 800x600 pixels and color depth of 16 bits per pixel.</dd> 
<dt><b>vncserver</b> <i>-kill :1</i></dt> 
<dd>Shuts down <b>Xvnc</b> server on display :1.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/tightvncserver.conf</dt> 
<dd>System-wide configuration file of TightVNC Server.</dd> 
<dt>$HOME/.vnc/tightvncserver.conf</dt> 
<dd>User configuration file of TightVNC Server. Its setting override system-wide configuration.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xvnc/">Xvnc</a></b>(1), <b><a href="/docs/linux/man/1-vncviewer/">vncviewer</a></b>(1), <b><a href="/docs/linux/man/1-vncpasswd/">vncpasswd</a></b>(1), <b>vncconnect</b>(1)</p> <h2>AUTHORS</h2>
<p>Original VNC was developed in AT&amp;T Laboratories Cambridge. TightVNC additions were implemented by Constantin Kaplinsky. Many other people participated in development, testing and support.</p>
<p><b>Man page authors:</b> <br/> Marcus Brinkmann &lt;Marcus.Brinkmann@ruhr-uni-bochum.de&gt;, <br/> Tim Waugh &lt;twaugh@redhat.com&gt;, <br/> Constantin Kaplinsky &lt;const@tightvnc.com&gt;</p>
