---
title: "setfx(1)"
name: "setfx"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setfx/"
description: "setfx – load user defined chorus / reverb mode effects"
---

<p>setfx – load user defined chorus / reverb mode effects</p> <h2>SYNOPSIS</h2>
<pre><code>setfx [-D devidx] [-F name] config-file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>setfx</b> command. This manual page was written for the Debian GNU/Linux distribution (but may be used by others), because the original program does not have a manual page.</p>
<p><b>setfx</b> is a program that will read configuration file, and then use it to set user defined chorus and reverb modes of AWE32 sound driver.</p> <h2>OPTIONS</h2>
<p>The program follows the usual UNIX command line syntax, but doesn't support long options (options starting with two dashes `-'). Here is a summary of the options is accepts:-</p>
<dl> 
<dt><b>-F [file]</b></dt> 
<dd>Specifies device file</dd> 
<dt><b>-D [index]</b></dt> 
<dd>Sets devices index. Use -1 for autoprobe</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sfxload/">sfxload</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Dmitry Eremin-Solenikov &lt;dbaryshkov@gmail.com&gt;, for the Debian GNU/Linux system.</p>
<p>The AWE32 driver and utilities were written by Takashi Iwai &lt;iwai@dragon.mm.t.u-tokyo.ac.jp&gt;.</p>
