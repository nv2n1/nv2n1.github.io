---
title: "pibootctl-save(1)"
name: "pibootctl-save"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibootctl-save/"
description: "pibootctl-save – pibootctl manual"
---

<p>pibootctl-save – pibootctl manual</p> <h2>SYNOPSIS</h2>
<pre><code>pibootctl save [-h] [-f] name</code></pre><h2>DESCRIPTION</h2>
<p>Store the current boot configuration under a given name.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>The name to save the current boot configuration under; can include any characters legal in a filename</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a brief help page for the command.</dd>
</dl><dl> 
<dt><b>-f, --force</b></dt> 
<dd>Overwrite an existing configuration, if one exists</dd>
</dl><h2>USAGE</h2>
<p>The <b>save</b> command is used to take a backup of the current boot configuration. In practice this creates a <i>PKZIP</i> &lt;<b>https://en.wikipedia.org/wiki/Zip_(file_format)</b>&gt; of the files that make up the boot configuration (<b>config.txt</b> et al.), and places it under the configured directory on the boot partition (usually <b>pibootctl</b>):</p> 
<pre>$ ls /boot/pibootctl
$ sudo pibootctl save foo
$ ls /boot/pibootctl
foo.zip
</pre>
<p>Note that by default, you cannot overwrite saved configurations, but this can be overridden with the <i>--force</i> option:</p> 
<pre>$ sudo pibootctl save foo
[Errno 17] File exists: 'foo.zip'
$ sudo pibootctl save -f foo
</pre>
<p>In the event that your system is rendered un-bootable, a boot configuration can be easily restored by extracting the PKZIP of a saved configuration into the boot partition (over-writing files as necessary). Alternatively you can use the load command (if the system can boot). The list command can be used to display all currently stored configurations.</p> <h2>AUTHOR</h2>
<p>Dave Jones</p> <h2>COPYRIGHT</h2>
<p>2019-2020 Dave Jones</p>
