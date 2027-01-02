---
title: "systunedump(8)"
name: "systunedump"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systunedump/"
description: "systunedump – Dumps /proc files for kernel tuning."
---

<p>systunedump – Dumps /proc files for kernel tuning.</p>
 <h2>SYNOPSIS</h2>
<pre><code>systunedump [ -c,--config configfile ] [ -h, --help ] [ -p, --path dumppath ] [ -v, --verbose ]</code></pre><h2>DESCRIPTION</h2>
<p>This program dumps elements of the /proc filesystem to standard output in a format which, if redirected to a file, can be used by the <b>systune(8)</b> utility.</p>
<p>Common usage:</p>
<p><b>systunedump &gt; </b><i>/etc/systune.conf</i></p>
<p><b>systunedump --config </b><i>/etc/systune.kernel20.dump</i><b> &gt; </b> <b>/etc/systune.kernel20.conf</b></p>
<p><b>systunedump --config </b><i>/dev/null</i><b> --path </b><i>/proc/sys/vm</i><b> &gt; </b> <b>/etc/systune.conf</b></p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --config </b><i>configfile</i></dt> 
<dd>Specify an alternative configuration file. The default is <i>/etc/systune.dump</i></dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a short explanation of the command syntax.</dd> 
<dt><b>-p, --path </b><i>dumppath</i></dt> 
<dd>Add the specified path to any items already listed in the configuration file. Items in the path must be separated by whitespace. All items in the path must begin <b>/proc/sys/</b>.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode: allow non-existent items in the path and configuration file to produce errors to standard error. Without this option, erroneous paths are discarded silently.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/systune.dump</i></dt> 
<dd>A file containing a list of paths to dump. Each pathname must begin with <b>/proc/sys/</b>. Comments, introduced by #, can be included; the whole line from the comment character onwards is discarded, together with any whitespace immediately preceding it.</dd>
</dl>
<p>The configuration file can be a file, such as <i>/etc/systune.conf</i>, that contains previously dumped data; the definition part of each line, after and including the colon, is discarded.</p>
 <h2>SEE ALSO</h2>
<p><b>systune (8).</b></p>
 <h2>AUTHOR</h2>
<p>Piotr Roszatycki &lt;dexter@debian.org&gt;.</p>
 <h2>THANKS</h2>
<p>Daniel Podlejski, Oliver Elphick.</p>
