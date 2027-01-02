---
title: "pibootctl-load(1)"
name: "pibootctl-load"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibootctl-load/"
description: "pibootctl-load – pibootctl manual"
---

<p>pibootctl-load – pibootctl manual</p> <h2>SYNOPSIS</h2>
<pre><code>pibootctl load [-h] [--no-backup] name</code></pre><h2>DESCRIPTION</h2>
<p>Overwrite the current boot configuration with a stored one.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>The name of the boot configuration to restore</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a brief help page for the command.</dd>
</dl><dl> 
<dt><b>--no-backup</b></dt> 
<dd>Don't take an automatic backup of the current boot configuration if one doesn't exist</dd>
</dl><h2>USAGE</h2>
<p>The <b>load</b> command is used to replace the current boot configuration with one previously stored. Effectively this simply unpacks the <i>PKZIP</i> &lt;<b>https://en.wikipedia.org/wiki/Zip_(file_format)</b>&gt; of the stored boot configuration into the boot partition, overwriting existing files.</p>
<p>If the current boot configuration has not been stored (with the save command), an automatically named backup will be saved first:</p> 
<pre>$ sudo pibootctl save default
$ sudo pibootctl set video.hdmi0.group=1 video.hdmi0.mode=4
$ sudo pibootctl load default
Backed up current configuration in backup-20200310-095646
</pre>
<p>This can be avoided with the <i>--no-backup</i> option.</p>
<p><b>WARNING:</b></p> <p>The command is written to guarantee that no files will ever be left half-written (files are unpacked to a temporary filename then atomically moved into their final location overwriting any existing file).</p><p>However, the utility cannot guarantee that in the event of an error, the configuration as a whole is not half-written (i.e. that one or more files failed to unpack). In other words, in the event of failure you cannot assume that the boot configuration is consistent.</p>
<h2>AUTHOR</h2>
<p>Dave Jones</p> <h2>COPYRIGHT</h2>
<p>2019-2020 Dave Jones</p>
