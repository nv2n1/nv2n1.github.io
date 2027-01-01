---

title: "gnome-ssh-askpass(1)"
name: "gnome-ssh-askpass"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-ssh-askpass/"
description: "gnome-ssh-askpass – prompts a user for a passphrase using GNOME"
---

<p><code>gnome-ssh-askpass</code> – prompts a user for a passphrase using GNOME</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnome-ssh-askpass [<var>message ...</var>]</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnome-ssh-askpass</code> is a GNOME-based passphrase dialog for use with OpenSSH. It is intended to be called by the <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1) program and not invoked directly. It allows <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1) to obtain a passphrase from a user, even if not connected to a terminal (assuming that an X display is available). This happens automatically in the case where <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1) is invoked from one's ~/.xsession or as one of the GNOME startup programs, for example.</p>
<p>In order to be called automatically by <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), the <code>SSH_ASKPASS</code> environment variable should be set to point to the location of <code>gnome-ssh-askpass</code>, or <code>gnome-ssh-askpass</code> should be installed as /usr/bin/ssh-askpass.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables are recognized:</p>
<dl> 
<dt><code>GNOME_SSH_ASKPASS_BG_COLOR</code></dt> 
<dd>Text area background color, specified as hexadecimal RGB or RRGGBB, optionally prefixed by “#” or “0x”.</dd> 
<dt><code>GNOME_SSH_ASKPASS_FG_COLOR</code></dt> 
<dd>Text area foreground color, specified as hexadecimal RGB or RRGGBB, optionally prefixed by “#” or “0x”.</dd> 
<dt><code>GNOME_SSH_ASKPASS_GRAB_POINTER</code></dt> 
<dd>If set, causes <code>gnome-ssh-askpass</code> to grab the mouse pointer before asking for a passphrase.</dd> 
<dt><code>GNOME_SSH_ASKPASS_GRAB_SERVER</code></dt> 
<dd>If set, causes <code>gnome-ssh-askpass</code> to grab the X server before asking for a passphrase.</dd> 
<dt><code>SSH_ASKPASS_PROMPT</code></dt> 
<dd>If set to <code>confirm</code>, show a yes-or-no prompt, defaulting to yes. If set to <code>none</code>, show a prompt with only a close button. Otherwise, show an OK-or-cancel prompt, defaulting to OK. This environment variable is typically set by <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), and should not normally be set manually.</dd>
</dl>
<p>Regardless of whether either <code>GNOME_SSH_ASKPASS_GRAB_POINTER</code> or <code>GNOME_SSH_ASKPASS_GRAB_SERVER</code> is set, <code>gnome-ssh-askpass</code> will grab the keyboard.</p>
