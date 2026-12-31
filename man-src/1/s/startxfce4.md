---

title: "startxfce4(1)"
name: "startxfce4"
section: "1"
letter: "s"
url: "/docs/linux/man/1-startxfce4/"
description: "startxfce4 – initialize an Xfce session"
---

<p>startxfce4 – initialize an Xfce session</p> <h2>SYNOPSIS</h2>
<pre><code>startxfce4</code></pre><h2>DESCRIPTION</h2>
<p><b>startxfce4</b> is a script responsible for starting an Xfce session. It runs <b>xinit</b> passing the file specified in the <b>FILES</b> subsection as an argument.</p>
<p>You may want to modify the default <b>xinitrc</b> file. In order to do that, copy <i>/etc/xdg/xfce4/xinitrc</i> to <i>~/.config/xfce4/xinitrc</i> and modify that file.</p> <h2>FILES</h2>
<dl> 
<dt>~/.config/xfce4/xinitrc</dt> 
<dd>User configuration file</dd> 
<dt>/etc/xdg/xfce4/xinitrc</dt> 
<dd>System wide configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xfce4-session/">xfce4-session</a></b>(1), <b><a href="/docs/linux/man/1-xinit/">xinit</a></b>(1), <b><a href="/docs/linux/man/1-dbus-launch/">dbus-launch</a></b>(1), <b><a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a></b>(1), <b>file:///usr/share/xfce4/doc/C/xfce4-use.html#xfce4-getting-started</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005 Emanuele Rocca <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
