---
title: "Xtightvnc(1)"
name: "xtightvnc"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xtightvnc/"
description: "Xvnc – an X server providing VNC connectivity"
---

<p>Xvnc – an X server providing VNC connectivity</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>Xvnc</b></dt> 
<dd>[:<i>display</i>] [-geometry <i>width</i>x<i>height</i>] [-depth <i>depth</i>] [-pixelformat rgb<i>NNN</i>|bgr<i>NNN</i>] [-udpinputport <i>port</i>] [-rfbport <i>port</i>] [-rfbwait <i>time</i>] [-nocursor] [-rfbauth <i>passwd-file</i>] [-httpd <i>dir</i>] [-httpport <i>port</i>] [-deferupdate <i>time</i>] [-economictranslate] [-lazytight] [-desktop <i>name</i>] [-alwaysshared] [-nevershared] [-dontdisconnect] [-viewonly] [-localhost] [-interface ipaddr] [-inetd] [-compatiblekbd] [<i>X-options</i>...]</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>Xvnc</b> is a VNC (Virtual Network Computing) server. It acts like an X server with a virtual display. The display can be seen by a VNC viewer application, which may be running on a different machine: see <b><a href="/docs/linux/man/1-vncviewer/">vncviewer</a></b>(1). Xvnc is built inside the source code tree of XFree86, and shares many options with it.</p>
<p>Normally, you don't need to start Xvnc manually; use the <b><a href="/docs/linux/man/1-vncserver/">vncserver</a></b>(1) wrapper script instead. This script sets reasonable defaults for Xvnc session, checks many error conditions etc.</p>
<p>Please read the <b>BUGS</b> section if you plan to use VNC on an untrusted network.</p> <h2>OPTIONS</h2>
<p>Xvnc supports many standard X server options and a number of VNC-specific options. To see what standard X server options are supported, please look at the <b>Xvnc</b> <i>-help</i> output and read the <b><a href="/docs/linux/man/1-xserver/">Xserver</a></b>(1) manual page for details on those options.</p>
<p>The VNC-specific options are as follows:</p>
<dl> 
<dt><b>-geometry</b> <i>width</i><b>x</b><i>height</i></dt> 
<dd>Set desktop width and height.</dd> 
<dt><b>-depth</b> <i>depth</i></dt> 
<dd>Set the colour depth of the visual to provide, in bits per pixel. Must be a value between 8 and 32.</dd> 
<dt><b>-pixelformat</b> <b>rgb</b><i>NNN</i>|<b>bgr</b><i>NNN</i></dt> 
<dd>Set colour format for pixels representation. The viewer can do the conversion to any other pixel format, but it is faster if the depth and pixel format of the server is the same as the equivalent values on the viewer display.</dd> 
<dt><b>-udpinputport</b> <i>port</i></dt> 
<dd>UDP port for keyboard/pointer data.</dd> 
<dt><b>-rfbport</b> <i>port</i></dt> 
<dd>TCP port for RFB protocol. The RFB protocol is used for communication between VNC server and clients.</dd> 
<dt><b>-rfbwait</b> <i>time</i></dt> 
<dd>Maximum time, in milliseconds, to wait for an RFB client (VNC viewer).</dd> 
<dt><b>-nocursor</b></dt> 
<dd>Don't put up a pointer cursor on the desktop.</dd> 
<dt><b>-rfbauth</b> <i>passwd-file</i></dt> 
<dd>Use authentication on RFB protocol from the specified file. The <i>passwd-file</i> can be created using the <b><a href="/docs/linux/man/1-vncpasswd/">vncpasswd</a></b>(1) utility.</dd> 
<dt><b>-httpd</b> <i>dir</i></dt> 
<dd>Serve files via HTTP protocol from the specified directory. Normally, Java viewer classes are stored in such directory.</dd> 
<dt><b>-httpport</b> <i>port</i></dt> 
<dd>TCP port on which Xvnc should listen for incoming HTTP connections (to allow access to the desktop from any Java-capable browser).</dd> 
<dt><b>-deferupdate</b> <i>time</i></dt> 
<dd>Time in milliseconds, to defer screen updates (default 40). Deferring updates helps to coalesce many small desktop changes into a few larger updates thus saving network bandwidth.</dd> 
<dt><b>-economictranslate</b></dt> 
<dd>Use less memory-hungry pixel format translation.</dd> 
<dt><b>-lazytight</b></dt> 
<dd>Disable the &quot;gradient&quot; filter in Tight encoding (TightVNC-specific). The &quot;gradient&quot; filter often helps to improve data compression ratios, but may slow down the server performance. Please note that this filter is never used when a client enables JPEG compression in the Tight encoding.</dd> 
<dt><b>-desktop</b> <i>name</i></dt> 
<dd>Set VNC desktop name (&quot;x11&quot; by default).</dd> 
<dt><b>-alwaysshared</b></dt> 
<dd>Always treat new clients as shared, never disconnect existing client on a new client connection.</dd> 
<dt><b>-nevershared</b></dt> 
<dd>Never treat new clients as shared, do not allow several simultaneous client connections.</dd> 
<dt><b>-dontdisconnect</b></dt> 
<dd>Don't disconnect existing clients when a new non-shared connection comes in, refuse new connection instead.</dd> 
<dt><b>-viewonly</b></dt> 
<dd>Don't accept keboard and pointer events from clients. All clients will be able to see the desktop but won't be able to control it.</dd> 
<dt><b>-localhost</b></dt> 
<dd>Only allow loopback connections from localhost. This option is useful in conjunction with SSH tunneling.</dd> 
<dt><b>-interface</b> <i>ipaddr</i></dt> 
<dd>Listen for client connections only on the network interface with given <i>ipaddr</i>.</dd> 
<dt><b>-inetd</b></dt> 
<dd>Xvnc is launched by inetd. This option causes <b>Xvnc</b> to redirect network input/output to stdin/stdout.</dd> 
<dt><b>-compatiblekbd</b></dt> 
<dd>Set META and ALT keys to the same X modifier flag, as in the original version of Xvnc by AT&amp;T labs (TightVNC-specific).</dd>
</dl> <h2>BUGS</h2>
<p>There are many security problems in current Xvnc implementation. It's recommended to restrict network access to Xvnc servers from untrusted network addresses. Probably, the best way to secure Xvnc server is to allow only loopback connections from the server machine (the <i>-localhost</i> option) and to use SSH tunneling for remote access to the Xvnc server. For details on SSH tunneling, see &lt;URL:http://www.cl.cam.ac.uk/Research/DTG/attarchive/vnc/sshvnc.html&gt; .</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-vncserver/">vncserver</a></b>(1), <b><a href="/docs/linux/man/1-vncviewer/">vncviewer</a></b>(1), <b><a href="/docs/linux/man/1-vncpasswd/">vncpasswd</a></b>(1), <b>vncconnect</b>(1), <b>sshd</b>(1)</p> <h2>AUTHORS</h2>
<p>Original VNC was developed in AT&amp;T Laboratories Cambridge. TightVNC additions were implemented by Constantin Kaplinsky. Many other people participated in development, testing and support.</p>
<p><b>Man page authors:</b> <br/> Marcus Brinkmann &lt;Marcus.Brinkmann@ruhr-uni-bochum.de&gt;, <br/> Tim Waugh &lt;twaugh@redhat.com&gt;, <br/> Constantin Kaplinsky &lt;const@tightvnc.com&gt;</p>
