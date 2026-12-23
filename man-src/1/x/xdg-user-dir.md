---

title: "xdg-user-dir(1)"
name: "xdg-user-dir"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdg-user-dir/"
description: "xdg-user-dir – Find an XDG user dir"
---

<p>xdg-user-dir – Find an XDG user dir</p> <h2>SYNOPSIS</h2>
<pre><code>xdg-user-dir [NAME]</code></pre><h2>DESCRIPTION</h2>
<p><b>xdg-user-dir</b> looks up the current path for one of the special XDG user dirs.</p>
<p>This command expects the name of an XDG user dir as argument. The possible names are:</p>
<p>DESKTOP</p>
<p>DOWNLOAD</p>
<p>TEMPLATES</p>
<p>PUBLICSHARE</p>
<p>DOCUMENTS</p>
<p>MUSIC</p>
<p>PICTURES</p>
<p>VIDEOS</p> <h2>FILES</h2>
<p>The values are looked up in the user-dirs.dirs file. This file is created by the xdg-user-dirs-update utility.</p> <h2>ENVIRONMENT</h2>
<p>The <b>XDG_CONFIG_HOME</b> environment variable determines where the user-dirs.dirs file is located.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xdg-user-dirs-update/">xdg-user-dirs-update</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Alexander Larsson</b> &lt;alexl@redhat.com&gt;</p>
<p>Developer</p>
