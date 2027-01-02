---
title: "gomconfig(8)"
name: "gomconfig"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gomconfig/"
description: "gomconfig – configuration tool for gom, a generic audio mixer"
---

<p>gomconfig – configuration tool for gom, a generic audio mixer</p>
 <h2>SYNOPSIS</h2>
<pre><code>gomconfig [--version | --force | --purge]</code></pre><h2>VERSION</h2>
<p><b></b>This manual page was distributed with <b>gom 0.30.5</b> (31 May 2004).</p>
 <h2>DESCRIPTION</h2>
<p><b>gomconfig</b> is an interactive, text based configuration tool for gom. It deals with files in ~/.gom/ for a normal user, and with files in /etc/gom/ for the superuser.</p>
<p>If gomconfig is run without arguments, it will check the validity of the current configuration and only go interactive if it is invalid.</p>
<p>Please see <i>gom</i>(1) for details about gom's configuration.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>--force</b></dt> 
<dd>Forces reconfiguration (even if current configuration is valid).</dd> 
<dt><b>--purge</b></dt> 
<dd>Removes configuration directory (~/.gom or /etc/gom, respectively) completely. This will run non-interactively, but will create a temporary backup.  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>Gomconfig</b> is part of the gom package.</p>
<p>Copyright (c) 1996-2009 Stephan Sürken &lt;absurd@olurdix.de&gt; GPL.</p>
<p>See <i>gom</i>(1) for details.</p>
 <h2>BUGS</h2>
<p>Gomconfig is probably overkill; you might prefer to simply use an editor (and gom itself) to change the configuration.</p>
 <h2>SEE ALSO</h2>
<p><i>gom</i>(1)</p>
