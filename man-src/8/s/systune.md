---
title: "systune(8)"
name: "systune"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systune/"
description: "systune – Kernel tuning through the /proc filesystem."
---

<p>systune – Kernel tuning through the /proc filesystem.</p>
 <h2>SYNOPSIS</h2>
<pre><code>systune [ -c, --config configfile ] [ -h, --help ] [ -v, --verbose ]</code></pre><h2>DESCRIPTION</h2>
<p>This program writes kernel parameters, previously saved in a configuration file, to the /proc filesystem. This enables kernel performance to be adjusted without recompiling the kernel.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --config </b><i>configfile</i></dt> 
<dd>Specify an alternative config file. The default is <i>/etc/systune.conf</i></dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a short explanation of syntax to standard output.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode: cause non-existent paths in the configuration to generate error output to standard error. Without this option, erroneous paths are discarded silently.  </dd>
</dl> <h2>CONFIGURATION FILE FORMAT</h2>
<p>Each definition takes a single line, in the form <i>path</i>:<i>definition</i>, where <i>path</i> must begin with <b>/proc/sys/</b>. Paths beginning with any other sequence are silently ignored.</p>
<p>Comments are introduced by the character #. The whole line from the # character onwards is discarded, together with any whitespace immediately preceding it.</p>
<p>Blank lines are ignored.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/systune.conf</i></dt> 
<dd>A file with saved kernel parameters. It is possible to generate this file with the <b>systunedump (8)</b> command.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>systunedump</b>(8).</p>
 <h2>AUTHOR</h2>
<p>Piotr Roszatycki &lt;dexter@debian.org&gt;.</p>
 <h2>THANKS</h2>
<p>Daniel Podlejski, Oliver Elphick.</p>
