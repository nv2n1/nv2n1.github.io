---
title: "tightvncpasswd(1)"
name: "tightvncpasswd"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tightvncpasswd/"
description: "vncpasswd – set passwords for VNC server"
---

<p>vncpasswd – set passwords for VNC server</p> <h2>SYNOPSIS</h2>
<pre><code>vncpasswd [file]
vncpasswd -t
vncpasswd -f</code></pre><h2>DESCRIPTION</h2>
<p>The <b>vncpasswd</b> utility should be used to create and change passwords for the TightVNC server authentication. <b>Xvnc</b> uses such passwords when started with the <b>-rfbauth</b> command-line option (or when started from the <b>vncserver</b> script).</p>
<p><b>vncpasswd</b> allows one to enter either one or two passwords. The first password is the primary one, the second password can be used for view-only authentication. <b>Xvnc</b> will restrict mouse and keyboard input from clients who authenticated with the view-only password. The <b>vncpasswd</b> utility asks interactively if it should set the second password.</p>
<p>The password file name defaults to <b>$HOME/.vnc/passwd</b> unless the <b>-t</b> command-line option was used (see the OPTIONS section below). The <b>$HOME/.vnc/</b> directory will be created if it does not exist.</p>
<p>Each password has to be longer than five characters (unless the <b>-f</b> command-line option was used, see its description below). Only the first eight characters are significant. If the primary password is too short, the program will abort. If the view-only password is too short, then only the primary password will be saved.</p>
<p>Unless a file name was provided in the command-line explicitly, this utility may perform certain sanity checks to prevent writing a password file into some hazardous place.</p>
<p>If at least one password was saved successfully, <b>vncpasswd</b> will exit with status code 0. Otherwise the returned status code will be set to 1.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
<dd>Write passwords into <b>/tmp/$USER-vnc/passwd</b>, creating the <b>/tmp/$USER-vnc/</b> directory if it does not exist, and checking the permissions on that directory (the mode must be 700). This option can help to improve security when your home partition may be shared via network (e.g. when using NFS).</dd> 
<dt><b>-f</b></dt> 
<dd>Filter mode. Read plain-text passwords from stdin, write encrypted versions to stdout. One or two passwords (full-control and view-only) can be supplied in the input stream, newline terminates a password. Note that in the filter mode, short or even empty passwords will be silently accepted.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-vncserver/">vncserver</a></b>(1), <b><a href="/docs/linux/man/1-xvnc/">Xvnc</a></b>(1), <b><a href="/docs/linux/man/1-vncviewer/">vncviewer</a></b>(1), <b>vncconnect</b>(1)</p> <h2>AUTHORS</h2>
<p>Original VNC was developed in AT&amp;T Laboratories Cambridge. TightVNC additions were implemented by Constantin Kaplinsky. Many other people participated in development, testing and support.</p>
<p><b>Man page authors:</b> <br/> Marcus Brinkmann &lt;Marcus.Brinkmann@ruhr-uni-bochum.de&gt;, <br/> Tim Waugh &lt;twaugh@redhat.com&gt;, <br/> Constantin Kaplinsky &lt;const@tightvnc.com&gt;</p>
