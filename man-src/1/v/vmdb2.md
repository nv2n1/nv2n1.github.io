---
title: "vmdb2(1)"
name: "vmdb2"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vmdb2/"
description: "vmdb2 – create a disk image with Debian installed"
---

<p>vmdb2 – create a disk image with Debian installed</p> <h2>SYNOPSIS</h2>
<pre><code>vmdb2 [--image=FILE] [--output=FILE] [--rootfs-tarball=FILE] [-h|--help] [--version] [-v|--verbose] [--log=FILE] [FILE]... vmdb SPECFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>vmdb2</b> reads a <i>specification file</i> that describes a disk image, and builds the corresponding image. The specification file uses YAML syntax, and contains a list of steps. Each step tells vmdb2 what to do next.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--image</b>=<i>FILE</i></dt> 
<dd>use existing image file/device <i>FILE</i></dd> 
<dt><b>--output</b>=<i>FILE</i></dt> 
<dd>create new image <i>FILE</i> (the size comes from the specification file)</dd> 
<dt><b>--rootfs-tarball</b>=<i>FILE</i></dt> 
<dd>store rootfs cache tar archives in <i>FILE</i></dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose output</dd> 
<dt><b>--log</b>=<i>FILE</i></dt> 
<dd>write log entries to <i>FILE</i> (default is to not write log files at all)</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl> <h2>EXAMPLE</h2>
<p>To build a disk image:</p>
 <pre>vmdb2 foo.vmdb --output foo.img -v --rootfs-tarball foo.tar.gz</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-debootstrap/">debootstrap</a></b>(8).</p>
<p><i>https://vmdb2.liw.fi/</i></p>
<p><i>/usr/share/doc/vmdb2/manual.html</i></p>
