---
title: "jigit(1)"
name: "jigit"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jigit/"
description: "jigit – Easy CD download tool"
---

<p>jigit – Easy CD download tool</p> <h2>SYNOPSIS</h2>
<pre><code>jigit &lt;distribution&gt;</code></pre><h2>DESCRIPTION</h2>
<p>jigit will automatically download the files needed to create a Debian/Ubuntu CD, using as many files available locally as possible before downloading any that are missing.</p>
<p>Configure jigit by editing /etc/jigit.conf or $HOME/.jigit.conf. The two settings that matter are:</p>
<dl> 
<dt><b>HOST</b></dt> 
<dd>The base URL of the jigit update site.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>Where jigit should store its temporary files. These may take up a LOT of space!</dd>
</dl> <h2>HOW IT WORKS</h2>
<p>jigit will download a configuration file from the remote host, along with jigdo and template files. It will scan your machine for any of the files it requires (e.g. in the apt cache), including any old CDs that you may have - simply tell it where to look when it asks. If any files are missing, jigit will download them. Once all files are available, jigit will build a new ISO image to match the one you would have downloaded.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jigdo-file/">jigdo-file</a></b>(1), <b>jigdump</b>(1), <b>jigsum</b>(1) and <b><a href="/docs/linux/man/1-mkimage/">mkimage</a></b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2019 Steve McIntyre (steve@einval.com)</p>
<p>jigit may be copied under the terms and conditions of version 2 of the GNU General Public License, as published by the Free Software Foundation (Cambridge, MA, USA).</p> <h2>AUTHOR</h2>
<p>Written by Steve McIntyre (steve@einval.com)</p>
