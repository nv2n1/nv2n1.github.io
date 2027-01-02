---
title: "cvsd(8)"
name: "cvsd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cvsd/"
description: "cvsd – chroot wrapper to run ‘cvs pserver’ more securely."
---

<p>cvsd – chroot wrapper to run ‘cvs pserver’ more securely.</p> <h2>SYNOPSIS</h2>
<pre><code>cvsd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>cvsd</b> is a wrapper program for cvs in pserver mode. it will run ‘cvs pserver’ under a special uid/gid in a chroot jail.</p>
<p><b>cvsd</b> is run as a daemon and is controlled through a configuration file (see <b>cvsd.conf</b>(5) ). It is relatively easy to configure and tools are provided for easily setting up a chroot jail (see <b>cvsd-buildroot(8)</b> ) and managing repositories (see <b>cvsd-passwd</b>(8) ).</p>
<p>See the README for more information and details to setting up a chroot jail and repositories.</p> <h2>OPTIONS</h2>
<p><b>cvsd</b> accepts the following options:</p>
<dl> 
<dt><b>-f, --config=FILE</b></dt> 
<dd>Use FILE as configfile (default is /etc/cvsd/cvsd.conf).</dd> 
<dt><b>--nofork</b></dt> 
<dd><b>cvsd</b> will not put itself in the background.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable debugging mode. <b>cvsd</b> will not put itself in the background and sends verbose debugging info to stderr. Otherwise cvsd handles connections as usual. This option is for debugging purposes only.</dd> 
<dt><b>--help</b></dt> 
<dd>Display short help and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cvsd.conf</b>(5) <b>cvsd-buildroot</b>(8) <b>cvsd-passwd</b>(8)</p> <h2>FILES</h2>
<p>/etc/cvsd/cvsd.conf - the configuration file (see <b>cvsd.conf(5)</b> )</p> <h2>AUTHOR</h2>
<p>Arthur de Jong &lt;arthur@arthurdejong.org&gt;.</p>
