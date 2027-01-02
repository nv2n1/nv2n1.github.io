---
title: "f3probe(1)"
name: "f3probe"
section: "1"
letter: "f"
url: "/docs/linux/man/1-f3probe/"
description: "f3probe – probe a block device for counterfeit flash memory"
---

<p><b>f3probe </b>- probe a block device for counterfeit flash memory</p> <h2>SYNOPSIS</h2>
<pre><code> f3probe [-lnt?V] [-b ORDER] [-s TYPE] [--block-order=ORDER]
          [--min-memory] [--destructive] [--reset-type=TYPE] [--time-ops]
          [--help] [--usage] [--version] &lt;DISK_DEV&gt;</code></pre><h2>DESCRIPTION</h2>
<p>F3 stands for Fight Flash Fraud, or Fight Fake Flash.</p>
<p><b>f3probe</b> probes a block device for counterfeit flash memory. If counterfeit, <b>f3probe</b> identifies the fake type and real memory size</p>
<p>Warning: THIS COMMAND IS EXPERIMENTAL.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-b</b>, <b>--block-order</b>=<i>ORDER</i></b></dt> 
<dd>Force block size of the drive to 2^<i>ORDER</i> Bytes.</dd> 
<dt><b><b>-l</b>, <b>--min-memory</b></b></dt> 
<dd>Trade speed for less use of memory.</dd> 
<dt><b><b>-n</b>, <b>--destructive</b></b></dt> 
<dd>Do not restore blocks of the device after probing it.</dd> 
<dt><b><b>-s</b>, <b>--reset-type</b>=<i>TYPE</i></b></dt> 
<dd>Reset method to use during the probe.</dd> 
<dt><b><b>-t</b>, <b>--time-ops</b></b></dt> 
<dd>Time reads, writes, and resets.</dd> 
<dt><b>-?, <b>--help</b></b></dt> 
<dd>Give this help list.</dd> 
<dt><b><b>--usage</b></b></dt> 
<dd>Give a short usage message.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print program version.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>f3brew</b>(1), <b>f3fix</b>(1), <b>f3read</b>(1), <b>f3write</b>(1)</p> <h2>AUTHOR</h2>
<p>The F3 was written by Michel Machado &lt;michel@digirati.com.br&gt;.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>
