---
title: "lirc-setup(1)"
name: "lirc-setup"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lirc-setup/"
description: "lirc-setup – Interactive lirc setup tool"
---

<p><b>lirc-setup</b> - Interactive lirc setup tool</p> <h2>SYNOPSIS</h2>
<pre><code>lirc-setup [output directory]</code></pre><h2>DESCRIPTION</h2>
<p>A simple GUI tool which creates a lirc configuration after some user dialogs which defines driver, device, modprobe actions, etc. The results are written as separate files in the output directory which defaults to lirc-setup.conf.d</p> <h2>FILES</h2>
<dl> 
<dt><b>configs</b></dt> 
<dd>The lirc hardware database. By default the file is searched for in ., .., /usr/share/lirc and the dir where lirc-setup lives. configs is a directory with a separate file for each meny entry. See the configs/README.</dd> 
<dt><b>lirc-setup.conf.d</b></dt> 
<dd>The output directory. On normal exits this contains at least a lircd.conf and lirc_options.conf file. Optional files lirc-modprobe.conf and lircmd.conf</dd>
</dl>
<p>Several other support files are downloaded from the lirc website as part of the configuration process.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b>http://sf.net/p/lirc-remotes</b></dt> 
<dd>The lirc remote configurations database, a separate project. lirc-setup fetches all remote configurations from this point.</dd>
</dl>
