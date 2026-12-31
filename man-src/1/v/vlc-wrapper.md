---

title: "vlc-wrapper(1)"
name: "vlc-wrapper"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vlc-wrapper/"
description: "vlc-wrapper – a wrapper to drop privileges with VLC"
---

<p>vlc-wrapper – a wrapper to drop privileges with VLC</p> <h2>SYNOPSIS</h2>
<pre><code>vlc-wrapper [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>VLC</b> wrapper to open privileged network ports. The ports it can open are 80, 443 and 554.</p>
 <h2>OPTIONS</h2>
<p>They will be passed to <b>VLC</b> with no modification.</p>
 <h2>USAGE</h2>
<p>The preferred way is to use <b>sudo</b> :</p>
<p> $ sudo vlc-wrapper --option1 --option2</p>
<p>You can also set the SUDO_UID environment variable:</p>
<p> # SUDO_UID=1000 vlc-wrapper --option1 --option2</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-vlc/">vlc</a></b>(1), <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Christophe Mutricy.</p>
